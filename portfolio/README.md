# Dineshkumar R — Animated Developer Portfolio (Python Flask)

A high-animation, responsive personal portfolio built with **Python Flask**, **SQLite**, **HTML5**, **CSS3**, and **Vanilla JavaScript** — ready to run locally or deploy directly to **PythonAnywhere**.

## Key Features
- **High-Craft Animations**: Boot preloader curtain reveal, interactive HTML5 canvas constellation backdrop, custom magnetic cursor with contextual labels, orbital hero tech visual, infinite marquee, scroll-progress spine, spotlight cursor glow, 3D tilt cards, holographic credential sheen, and scroll-drawn timeline.
- **Live Interactive Project Mockups**:
  - **Smart Cities Bus Tracking System** (`https://dirtymens.pythonanywhere.com`) — Animated GPS route map with pulsing bus marker & ETA HUD.
  - **Akila Traders** (`https://akilatraders.pythonanywhere.com`) — Interactive 3-step crackers e-commerce order pipeline (`Select Product → Checkout & Address → WhatsApp Confirmation`).
- **Verified Details from Certificates**:
  - **ApexPlanet Software Pvt Ltd** — Data Analytics Internship (`01 Jul – 30 Jul 2026`, Certificate ID `APSPL2641123`)
  - **NPTEL | IIT Madras** — Cyber Security and Privacy (**Elite**, `60%`, Assignments `25/25`, Proctored `34.95/75`, Roll No `NPTEL25CS116S154301989`)
  - **GUVI | HCL** — DSA using Java (`Jan – Jun 2025`, Issued `June 16, 2025`, ID `203PQ1G5g7MyDw3901`)
- **In-Page Document Previews**: Embedded modal preview for your Resume PDF and all three certificates (plus direct Google Drive & GUVI verify links).
- **Flask + SQLite Backend**:
  - `POST /api/contact` — Validates & stores contact submissions in SQLite (includes honeypot spam protection).
  - `GET /api/portfolio` — Full portfolio JSON endpoint.
  - `GET /api/stats` & `POST /api/track/<event>` — Live page views & click tracking.
  - `GET /admin/messages` — Password-protected inbox to read/delete messages and view stats.

## Run Locally
```powershell
pip install -r requirements.txt
python app.py
```
Open `http://127.0.0.1:5000` in your browser.

### Optional Environment Variables (`.env`)
Copy `.env.example` to `.env`:
```env
FLASK_SECRET_KEY=your-random-secret
ADMIN_PASSWORD=your-secure-password
FLASK_DEBUG=0
```
Default local admin password if `.env` is not set: `dinesh2026` (at `/admin/login`).

## Deploy to PythonAnywhere
1. Upload this project folder to `/home/<username>/portfolio` (or clone from GitHub).
2. Create a virtualenv and install requirements:
   ```bash
   pip install -r requirements.txt
   ```
3. In the **Web** tab, create a Flask web app pointing WSGI file to:
   ```python
   import sys
   path = '/home/<username>/portfolio'
   if path not in sys.path:
       sys.path.append(path)

   from app import app as application
   ```
4. Set `FLASK_SECRET_KEY` and `ADMIN_PASSWORD` in your `.env` file and click **Reload**.
