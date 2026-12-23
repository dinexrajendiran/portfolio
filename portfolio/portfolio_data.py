"""Structured portfolio data sourced directly from Dineshkumar R's resume,
verified certificates (ApexPlanet, NPTEL, GUVI), and live project links.
"""

PROFILE = {
    "name": "DINESHKUMAR R",
    "short_name": "Dinesh",
    "monogram": "DR",
    "role": "Entry-Level Software Developer",
    "rotating_roles": [
        "Python Flask Developer",
        "Full-Stack Web Builder",
        "Data Analytics Intern",
        "Java & DSA Problem Solver",
    ],
    "location": "Kallakurichi, India",
    "study_location": "Coimbatore, India",
    "phone": "+91 9042683836",
    "phone_raw": "9042683836",
    "whatsapp_url": "https://wa.me/919042683836?text=Hi%20Dineshkumar%2C%20I%20visited%20your%20portfolio%20and%20would%20like%20to%20connect.",
    "email": "dineshrajendiran28@gmail.com",
    "github_url": "https://github.com/dinexrajendiran",
    "github_handle": "github.com/dinexrajendiran",
    "linkedin_url": "https://www.linkedin.com/in/dineshkumar-r-b7738a3b1",
    "linkedin_handle": "in/dineshkumar-r-b7738a3b1",
    "resume_url": "https://drive.google.com/file/d/1q8DLhiXqZdPt9caNS5lERn3O0mqEYf1f/view?usp=drivesdk",
    "resume_embed_url": "https://drive.google.com/file/d/1q8DLhiXqZdPt9caNS5lERn3O0mqEYf1f/preview",
    "status": "Open to Entry-Level Opportunities · Class of 2027",
    "summary": (
        "Motivated B.Tech Information Technology student with foundational knowledge of "
        "Java, Python, C, SQL, HTML, CSS, JavaScript, Bootstrap, and Python Flask. "
        "Developed an academic project focused on real-time bus tracking, incorporating "
        "driver GPS, secure login, route and stop information, and a responsive user interface. "
        "Familiar with object-oriented programming and data structures and algorithms. "
        "A quick learner with communication and teamwork skills, seeking an entry-level "
        "opportunity to contribute to software development activities while continuing to "
        "build technical expertise."
    ),
    "highlights": [
        {"value": "2", "suffix": "+", "label": "Live Deployed Apps"},
        {"value": "1", "suffix": "", "label": "Client Web Delivery"},
        {"value": "3", "suffix": "", "label": "Verified Credentials"},
        {"value": "100", "suffix": "%", "label": "SSLC Board Score"},
    ],
    "strengths": [
        "Quick Learner",
        "Adaptability",
        "Communication",
        "Teamwork",
        "Interest in Learning New Technologies",
    ],
    "languages": [
        {"name": "Tamil", "level": "Native"},
        {"name": "English", "level": "Professional Working"},
    ],
}

SKILL_CATEGORIES = [
    {"id": "all", "label": "All Skills"},
    {"id": "languages", "label": "Languages"},
    {"id": "frontend", "label": "Frontend"},
    {"id": "backend", "label": "Backend"},
    {"id": "database", "label": "Database"},
    {"id": "cs-core", "label": "CS Core"},
]

SKILLS = [
    {
        "name": "Java",
        "category": "languages",
        "category_label": "Programming Language",
        "level": 86,
        "tag": "DSA Certified",
        "context": "Core OOP concepts, problem solving, and data structures & algorithms (GUVI certified).",
        "icon": "code",
    },
    {
        "name": "Python",
        "category": "languages",
        "category_label": "Programming Language",
        "level": 88,
        "tag": "Primary Stack",
        "context": "Backend engineering with Flask, scripting, database workflows, and data analytics.",
        "icon": "terminal",
    },
    {
        "name": "C",
        "category": "languages",
        "category_label": "Programming Language",
        "level": 76,
        "tag": "Foundations",
        "context": "Procedural programming fundamentals, pointers, memory logic, and algorithmic basics.",
        "icon": "cpu",
    },
    {
        "name": "HTML5",
        "category": "frontend",
        "category_label": "Frontend Technology",
        "level": 92,
        "tag": "Production Used",
        "context": "Semantic markup and accessible page architecture across desktop and mobile devices.",
        "icon": "layout",
    },
    {
        "name": "CSS3",
        "category": "frontend",
        "category_label": "Frontend Technology",
        "level": 86,
        "tag": "Production Used",
        "context": "Responsive layouts, custom animations, modern flexbox/grid systems, and UI polish.",
        "icon": "sparkles",
    },
    {
        "name": "JavaScript",
        "category": "frontend",
        "category_label": "Frontend Technology",
        "level": 82,
        "tag": "Production Used",
        "context": "Interactive DOM updates, GPS live view logic, cart/checkout flows, and API calls.",
        "icon": "zap",
    },
    {
        "name": "Bootstrap",
        "category": "frontend",
        "category_label": "Frontend Framework",
        "level": 88,
        "tag": "Production Used",
        "context": "Rapid mobile-first responsive UI delivery for both bus tracking and Akila Traders.",
        "icon": "grid",
    },
    {
        "name": "Python Flask",
        "category": "backend",
        "category_label": "Backend Technology",
        "level": 90,
        "tag": "Core Backend",
        "context": "REST endpoints, Jinja2 templating, authentication flows, and PythonAnywhere hosting.",
        "icon": "server",
    },
    {
        "name": "SQL",
        "category": "database",
        "category_label": "Database",
        "level": 82,
        "tag": "Data Layer",
        "context": "Schema design, CRUD queries, joins, and structured data integrity.",
        "icon": "database",
    },
    {
        "name": "SQLite",
        "category": "database",
        "category_label": "Database",
        "level": 84,
        "tag": "Production Used",
        "context": "Lightweight persistent storage powering real-time bus telemetry and web apps.",
        "icon": "layers",
    },
    {
        "name": "OOP",
        "category": "cs-core",
        "category_label": "CS Fundamentals",
        "level": 86,
        "tag": "Core Principle",
        "context": "Encapsulation, inheritance, polymorphism, and abstraction applied in Java & Python.",
        "icon": "boxes",
    },
    {
        "name": "DSA",
        "category": "cs-core",
        "category_label": "CS Fundamentals",
        "level": 84,
        "tag": "GUVI Verified",
        "context": "Arrays, linked lists, stacks, queues, trees, recursion, searching & sorting in Java.",
        "icon": "git-branch",
    },
]

PROJECTS = [
    {
        "id": "bus-tracking",
        "index": "01",
        "title": "Smart Cities Bus Tracking System",
        "subtitle": "Real-Time GPS Transit Platform",
        "category": "Academic Project · Full-Stack",
        "duration": "July 2025 – October 2025",
        "live_url": "https://dirtymens.pythonanywhere.com",
        "host": "PythonAnywhere",
        "accent": "cyan",
        "mockup_type": "bus-map",
        "short_desc": (
            "A live web platform enabling commuters to track bus locations in real time "
            "via driver GPS feeds, secure driver login, route details, stop lists, and ETA schedules."
        ),
        "bullets": [
            "Developed a real-time bus tracking system using driver GPS and secure driver login.",
            "Enabled users to view live bus location, route details, stop names, and arrival and departure times.",
            "Implemented a responsive user interface to support access across mobile and desktop devices.",
            "Worked on database management to support data accuracy and real-time information updates.",
        ],
        "tech": ["HTML5", "CSS3", "JavaScript", "Bootstrap", "Python Flask", "SQLite"],
        "flow": [
            {"step": "01", "title": "Driver Auth", "desc": "Secure login session authenticates authorized drivers."},
            {"step": "02", "title": "Live GPS Feed", "desc": "Browser geolocation streams live coordinates to Flask backend."},
            {"step": "03", "title": "SQLite Sync", "desc": "Real-time positions, route info, and stops stored accurately."},
            {"step": "04", "title": "Passenger View", "desc": "Responsive UI shows live map, stops, and arrival/departure times."},
        ],
        "highlights": [
            "Secure Driver Portal",
            "Live Coordinate Updates",
            "Route & Stop Schedules",
            "Mobile + Desktop Responsive",
        ],
    },
    {
        "id": "akila-traders",
        "index": "02",
        "title": "Akila Traders",
        "subtitle": "Crackers E-Commerce & WhatsApp Checkout",
        "category": "Freelance Client Project · Live Store",
        "duration": "Client Delivery · Live",
        "live_url": "https://akilatraders.pythonanywhere.com",
        "host": "PythonAnywhere",
        "accent": "amber",
        "mockup_type": "store-flow",
        "short_desc": (
            "A custom commercial storefront built for a crackers retail client—allowing customers "
            "to browse products, fill checkout & delivery address details, and confirm orders directly via WhatsApp."
        ),
        "bullets": [
            "Designed and built a dedicated web storefront tailored for the client's crackers shop business.",
            "Engineered a frictionless 3-step purchase pipeline: select products → checkout & delivery address → instant WhatsApp confirmation.",
            "Built responsive catalog, cart calculations, and order summary templates with Bootstrap and JavaScript.",
            "Deployed the full Python Flask backend live on PythonAnywhere for real customer orders.",
        ],
        "tech": ["HTML5", "CSS3", "JavaScript", "Bootstrap", "Python Flask", "PythonAnywhere"],
        "flow": [
            {"step": "01", "title": "Browse & Select", "desc": "Customers explore crackers catalog and pick desired quantities."},
            {"step": "02", "title": "Cart & Address", "desc": "Dynamic checkout collects delivery address & customer details."},
            {"step": "03", "title": "Order Summary", "desc": "Flask validates selection and formats a structured bill message."},
            {"step": "04", "title": "WhatsApp Confirm", "desc": "One-tap redirect sends the complete order straight to the shop owner."},
        ],
        "highlights": [
            "Real Client Deployment",
            "Zero-Friction WhatsApp Flow",
            "Mobile-First Shopping UX",
            "Custom Flask Web App",
        ],
    },
]

INTERNSHIPS = [
    {
        "id": "apexplanet-da",
        "role": "Data Analytics Intern",
        "company": "ApexPlanet Software Pvt Ltd",
        "period": "01 July, 2026 – 30 July, 2026",
        "duration": "4 Weeks & 1 Day",
        "mode": "Virtual / Online",
        "cert_id": "APSPL2641123",
        "accreditation": "MSME & AICTE Recognized · Est. 2022",
        "company_url": "https://www.apexplanet.in",
        "certificate_url": "https://drive.google.com/file/d/1VyvflrYpDra-PbSPOMDko86TWCWaMgie/view?usp=drivesdk",
        "certificate_embed_url": "https://drive.google.com/file/d/1VyvflrYpDra-PbSPOMDko86TWCWaMgie/preview",
        "summary": (
            "Completed a structured internship program in the domain of Data Analytics under "
            "the guidance of ApexPlanet Software Pvt. Ltd. Actively participated in assigned "
            "tasks, project development activities, and practical learning exercises."
        ),
        "highlights": [
            "Domain focus: Data Analytics",
            "Assigned analytical tasks & guided project development",
            "Hands-on practical learning exercises & problem solving",
            "Verified Certificate ID: APSPL2641123 (QR verifiable)",
        ],
        "tags": ["Data Analytics", "Project Development", "Practical Labs", "Virtual Internship"],
    },
]

CERTIFICATES = [
    {
        "id": "nptel-cyber",
        "category": "certification",
        "badge": "ELITE",
        "badge_tone": "lime",
        "title": "Cyber Security and Privacy",
        "issuer": "NPTEL · IIT Madras",
        "sub_issuer": "Funded by MoE, Govt. of India · SWAYAM · Skill India",
        "date": "Jul – Oct 2025",
        "duration": "12-Week Course",
        "cert_id": "NPTEL25CS116S154301989",
        "metrics": [
            {"label": "Consolidated", "value": "60%"},
            {"label": "Assignments", "value": "25/25"},
            {"label": "Proctored Exam", "value": "34.95/75"},
            {"label": "Credits", "value": "3 or 4"},
        ],
        "extra": "Among 9,907 certified candidates nationwide.",
        "drive_url": "https://drive.google.com/file/d/1UK2wvdAcn5799iPb6bMUSPgciCZsUZG9/view?usp=drivesdk",
        "embed_url": "https://drive.google.com/file/d/1UK2wvdAcn5799iPb6bMUSPgciCZsUZG9/preview",
        "verify_url": None,
        "highlights": [
            "Perfect 25/25 score in weekly online assignments",
            "Awarded Elite tier certificate by IIT Madras",
            "3 or 4 academic credits recommended",
            "Signed by Prof. Andrew Thangaraj & Prof. Vignesh Muthuvijayan",
        ],
    },
    {
        "id": "guvi-dsa-java",
        "category": "certification",
        "badge": "VERIFIED",
        "badge_tone": "cyan",
        "title": "DSA using Java",
        "issuer": "GUVI | HCL",
        "sub_issuer": "Google for Education Partner · ISO 9001-27001 Certified",
        "date": "Jan – Jun 2025",
        "duration": "Issued: June 16, 2025",
        "cert_id": "203PQ1G5g7MyDw3901",
        "metrics": [
            {"label": "Language", "value": "Java"},
            {"label": "Focus", "value": "DSA"},
            {"label": "Issued", "value": "Jun 2025"},
            {"label": "Status", "value": "Valid"},
        ],
        "extra": "Certified by M. Arunprakash, Founder & CEO, GUVI Geek Networks.",
        "drive_url": "https://drive.google.com/file/d/1Bgmw40GvGkn_m1sLB_rvKXsnWKgK35IX/view?usp=drivesdk",
        "embed_url": "https://drive.google.com/file/d/1Bgmw40GvGkn_m1sLB_rvKXsnWKgK35IX/preview",
        "verify_url": "https://www.guvi.in/certificate?id=203PQ1G5g7MyDw3901",
        "highlights": [
            "6-month training window (January 2025 – June 2025)",
            "Mastered core data structures and algorithmic patterns in Java",
            "Official online verification available via GUVI portal",
            "Credential ID: 203PQ1G5g7MyDw3901",
        ],
    },
    {
        "id": "apexplanet-cert",
        "category": "internship",
        "badge": "INTERNSHIP",
        "badge_tone": "amber",
        "title": "Data Analytics Internship",
        "issuer": "ApexPlanet Software Pvt Ltd",
        "sub_issuer": "MSME & AICTE Recognized · Virtual / Online",
        "date": "Jul 2026",
        "duration": "01 Jul – 30 Jul 2026",
        "cert_id": "APSPL2641123",
        "metrics": [
            {"label": "Domain", "value": "Analytics"},
            {"label": "Duration", "value": "4w 1d"},
            {"label": "Mode", "value": "Online"},
            {"label": "Status", "value": "Completed"},
        ],
        "extra": "Completed assigned tasks, project development, and practical exercises.",
        "drive_url": "https://drive.google.com/file/d/1VyvflrYpDra-PbSPOMDko86TWCWaMgie/view?usp=drivesdk",
        "embed_url": "https://drive.google.com/file/d/1VyvflrYpDra-PbSPOMDko86TWCWaMgie/preview",
        "verify_url": None,
        "highlights": [
            "Intensive 4 Weeks & 1 Day Data Analytics program",
            "Recognized by MSME & AICTE",
            "Hands-on project development & practical exercises",
            "Certificate ID: APSPL2641123",
        ],
    },
]

EDUCATION = [
    {
        "index": "01",
        "degree": "B.Tech – Information Technology",
        "institution": "Hindusthan College of Engineering and Technology",
        "location": "Coimbatore, Tamil Nadu",
        "period": "September 2023 – May 2027",
        "badge": "EXPECTED MAY 2027",
        "score_label": "Undergraduate",
        "score_value": "2027",
        "score_numeric": 100,
        "detail": "Core focus on Software Development, Data Structures & Algorithms, OOP, Database Systems, and Web Technologies.",
    },
    {
        "index": "02",
        "degree": "Higher Secondary (Class XII)",
        "institution": "St. Joseph Higher Secondary School",
        "location": "Ulagankathan, Tamil Nadu",
        "period": "June 2022 – April 2023",
        "badge": "DISTINCTION",
        "score_label": "Percentage",
        "score_value": "78.8%",
        "score_numeric": 78.8,
        "detail": "Built strong analytical, mathematical, and computer science foundations ahead of engineering studies.",
    },
    {
        "index": "03",
        "degree": "SSLC (Class X)",
        "institution": "St. Joseph Higher Secondary School",
        "location": "Ulagankathan, Tamil Nadu",
        "period": "June 2020 – April 2021",
        "badge": "PERFECT SCORE",
        "score_label": "Percentage",
        "score_value": "100%",
        "score_numeric": 100,
        "detail": "Achieved a perfect 100% score reflecting consistency, discipline, and academic dedication.",
    },
]

def get_public_payload():
    return {
        "profile": PROFILE,
        "skill_categories": SKILL_CATEGORIES,
        "skills": SKILLS,
        "projects": PROJECTS,
        "internships": INTERNSHIPS,
        "certificates": CERTIFICATES,
        "education": EDUCATION,
    }
