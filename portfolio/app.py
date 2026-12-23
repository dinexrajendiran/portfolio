import os
import re
import sqlite3
import secrets
from datetime import datetime, timezone
from functools import wraps

from dotenv import load_dotenv
from flask import (
    Flask,
    g,
    jsonify,
    redirect,
    render_template,
    request,
    session,
    url_for,
)

from portfolio_data import (
    CERTIFICATES,
    EDUCATION,
    INTERNSHIPS,
    PROFILE,
    PROJECTS,
    SKILLS,
    SKILL_CATEGORIES,
    get_public_payload,
)

load_dotenv()

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
DB_PATH = os.path.join(BASE_DIR, "portfolio.db")

app = Flask(__name__)
app.config["SECRET_KEY"] = os.environ.get("FLASK_SECRET_KEY") or secrets.token_hex(32)
ADMIN_PASSWORD = os.environ.get("ADMIN_PASSWORD", "dinesh2026")

EMAIL_RE = re.compile(r"^[^@\s]+@[^@\s]+\.[^@\s]+$")


# ---------------------------------------------------------------------------
# Database helpers (SQLite)
# ---------------------------------------------------------------------------
def get_db():
    if "db" not in g:
        conn = sqlite3.connect(DB_PATH)
        conn.row_factory = sqlite3.Row
        g.db = conn
    return g.db


@app.teardown_appcontext
def close_db(exception=None):
    db = g.pop("db", None)
    if db is not None:
        db.close()


def init_db():
    conn = sqlite3.connect(DB_PATH)
    cur = conn.cursor()
    cur.execute(
        """
        CREATE TABLE IF NOT EXISTS messages (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL,
            email TEXT NOT NULL,
            subject TEXT NOT NULL,
            message TEXT NOT NULL,
            created_at TEXT NOT NULL,
            ip_hint TEXT
        )
        """
    )
    cur.execute(
        """
        CREATE TABLE IF NOT EXISTS metrics (
            key TEXT PRIMARY KEY,
            count INTEGER NOT NULL DEFAULT 0,
            updated_at TEXT NOT NULL
        )
        """
    )
    now = datetime.now(timezone.utc).isoformat()
    for key in ("page_views", "project_bus_clicks", "project_akila_clicks", "resume_clicks"):
        cur.execute(
            "INSERT OR IGNORE INTO metrics (key, count, updated_at) VALUES (?, 0, ?)",
            (key, now),
        )
    conn.commit()
    conn.close()


def increment_metric(key: str) -> int:
    db = get_db()
    now = datetime.now(timezone.utc).isoformat()
    db.execute(
        """
        INSERT INTO metrics (key, count, updated_at)
        VALUES (?, 1, ?)
        ON CONFLICT(key) DO UPDATE SET count = count + 1, updated_at = excluded.updated_at
        """,
        (key, now),
    )
    db.commit()
    row = db.execute("SELECT count FROM metrics WHERE key = ?", (key,)).fetchone()
    return int(row["count"]) if row else 1


def get_metrics_snapshot():
    db = get_db()
    rows = db.execute("SELECT key, count FROM metrics").fetchall()
    return {row["key"]: int(row["count"]) for row in rows}


init_db()


# ---------------------------------------------------------------------------
# Security headers
# ---------------------------------------------------------------------------
@app.after_request
def add_security_headers(response):
    response.headers["X-Content-Type-Options"] = "nosniff"
    response.headers["X-Frame-Options"] = "SAMEORIGIN"
    response.headers["Referrer-Policy"] = "strict-origin-when-cross-origin"
    return response


# ---------------------------------------------------------------------------
# Public Routes
# ---------------------------------------------------------------------------
@app.route("/")
def index():
    views = increment_metric("page_views")
    return render_template(
        "index.html",
        profile=PROFILE,
        skill_categories=SKILL_CATEGORIES,
        skills=SKILLS,
        projects=PROJECTS,
        internships=INTERNSHIPS,
        certificates=CERTIFICATES,
        education=EDUCATION,
        views=views,
        current_year=datetime.now().year,
    )


@app.route("/api/portfolio", methods=["GET"])
def api_portfolio():
    payload = get_public_payload()
    payload["stats"] = get_metrics_snapshot()
    return jsonify(payload)


@app.route("/api/projects", methods=["GET"])
def api_projects():
    return jsonify({"projects": PROJECTS})


@app.route("/api/stats", methods=["GET"])
def api_stats():
    return jsonify(get_metrics_snapshot())


@app.route("/api/track/<event_key>", methods=["POST"])
def api_track(event_key):
    allowed = {
        "project_bus_clicks",
        "project_akila_clicks",
        "resume_clicks",
        "whatsapp_clicks",
        "cert_views",
    }
    if event_key not in allowed:
        return jsonify({"ok": False, "error": "Unknown event"}), 400
    count = increment_metric(event_key)
    return jsonify({"ok": True, "key": event_key, "count": count})


@app.route("/api/contact", methods=["POST"])
def api_contact():
    data = request.get_json(silent=True) or request.form.to_dict()

    # Honeypot spam trap
    if (data.get("website") or "").strip():
        return jsonify({"ok": True, "message": "Thank you! Your message has been received."})

    name = (data.get("name") or "").strip()
    email = (data.get("email") or "").strip()
    subject = (data.get("subject") or "Portfolio Inquiry").strip()
    message = (data.get("message") or "").strip()

    errors = []
    if len(name) < 2 or len(name) > 100:
        errors.append("Please enter your name (2–100 characters).")
    if not EMAIL_RE.match(email) or len(email) > 160:
        errors.append("Please enter a valid email address.")
    if len(subject) < 2 or len(subject) > 140:
        errors.append("Please provide a short subject.")
    if len(message) < 10 or len(message) > 2500:
        errors.append("Message should be between 10 and 2500 characters.")

    if errors:
        return jsonify({"ok": False, "errors": errors}), 400

    db = get_db()
    created_at = datetime.now(timezone.utc).strftime("%Y-%m-%d %H:%M UTC")
    ip_raw = (request.headers.get("X-Forwarded-For") or request.remote_addr or "").split(",")[0].strip()
    ip_hint = ip_raw[:45] if ip_raw else "unknown"

    cur = db.execute(
        """
        INSERT INTO messages (name, email, subject, message, created_at, ip_hint)
        VALUES (?, ?, ?, ?, ?, ?)
        """,
        (name, email, subject, message, created_at, ip_hint),
    )
    db.commit()

    return (
        jsonify(
            {
                "ok": True,
                "id": cur.lastrowid,
                "message": "Message sent successfully! Dineshkumar will get back to you soon.",
            }
        ),
        201,
    )


@app.route("/health", methods=["GET"])
def health():
    return jsonify({"status": "ok", "service": "dineshkumar-portfolio"})


# ---------------------------------------------------------------------------
# Password-Protected Admin Inbox
# ---------------------------------------------------------------------------
def login_required(fn):
    @wraps(fn)
    def wrapper(*args, **kwargs):
        if not session.get("admin_authenticated"):
            return redirect(url_for("admin_login"))
        return fn(*args, **kwargs)

    return wrapper


@app.route("/admin/login", methods=["GET", "POST"])
def admin_login():
    error = None
    if request.method == "POST":
        pwd = request.form.get("password", "")
        if secrets.compare_digest(pwd, ADMIN_PASSWORD):
            session["admin_authenticated"] = True
            return redirect(url_for("admin_messages"))
        error = "Invalid password."
    return render_template("admin_messages.html", mode="login", error=error, profile=PROFILE)


@app.route("/admin/logout", methods=["POST"])
def admin_logout():
    session.pop("admin_authenticated", None)
    return redirect(url_for("index"))


@app.route("/admin/messages", methods=["GET"])
@login_required
def admin_messages():
    db = get_db()
    rows = db.execute(
        "SELECT id, name, email, subject, message, created_at FROM messages ORDER BY id DESC"
    ).fetchall()
    return render_template(
        "admin_messages.html",
        mode="inbox",
        messages=rows,
        stats=get_metrics_snapshot(),
        profile=PROFILE,
    )


@app.route("/admin/messages/<int:msg_id>/delete", methods=["POST"])
@login_required
def admin_delete_message(msg_id):
    db = get_db()
    db.execute("DELETE FROM messages WHERE id = ?", (msg_id,))
    db.commit()
    return redirect(url_for("admin_messages"))


if __name__ == "__main__":
    debug_flag = os.environ.get("FLASK_DEBUG", "0") == "1"
    app.run(host="127.0.0.1", port=int(os.environ.get("PORT", 5000)), debug=debug_flag)
