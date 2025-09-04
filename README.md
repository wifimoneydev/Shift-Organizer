
T2C Shift Organizer

An AI-powered shift scheduling app for Trash2Cash (T2C) that helps supervisors and staff plan, publish, and manage work shifts with minimal back-and-forth.

1) What this product is (plain English)

T2C Shift Organizer is a web app with two portals:
	•	Admin Portal (supervisors/owners): create and publish schedules, view staff availability, approve leave, and monitor coverage.
	•	Staff Portal: set availability (e.g., tick a calendar for days you can work), request time off, and see assigned shifts.

The long-term goal is to let the system auto-generate fair, compliant, and cost-effective shift plans based on constraints such as staff availability, leave, skills/roles, required headcount, rest windows, and business rules.

⸻

2) Full-strength vision (practical, real-world)

When fully built, the system should:
	•	Automate scheduling: Given staffing needs (e.g., “3 morning, 2 evening, 1 night per outlet”), the engine assigns people automatically respecting:
	•	Availability, approved leave/sick days
	•	Legal/rest requirements (e.g., 12h rest, max weekly hours)
	•	Skill or role requirements (e.g., supervisor per shift)
	•	Fairness (balance weekends/undesirable shifts)
	•	Site/location coverage
	•	Real-time adjustments: If someone calls in sick, the system suggests the best replacement and updates the schedule.
	•	Leave workflow: Staff request time off; admins approve/deny; the engine avoids scheduling conflicts.
	•	Shift swaps: Staff can propose swaps; admins approve with one click; schedule updates instantly.
	•	Forecast-aware staffing: Use past demand (by day/season) to predict and suggest headcount per shift.
	•	Compliance & audit: Guardrails for rest periods, maximum hours; maintain logs and reports.
	•	Comms: Notify staff of new schedules/changes via email/SMS/WhatsApp push.
	•	Integrations: Payroll export, HRIS, Slack/Teams, calendar sync (Google/Outlook).
	•	Multi-location: Manage multiple sites/outlets with separate coverage rules.
	•	Mobile-friendly: Staff can manage availability and see shifts from their phones.

⸻

3) MVP scope (what we built now)

The current MVP focuses on core scaffolding so you can click around end-to-end:
	•	Backend (Flask + SQLAlchemy + SQLite):
	•	Data models for User and Shift.
	•	Basic API routes for health and CRUD (seed versions).
	•	Login endpoint that accepts email, password, and role and returns a fake token (good enough to wire the frontend).
	•	CORS enabled so the Next.js frontend can talk to Flask locally.
	•	Frontend (Next.js + React + TypeScript + Tailwind):
	•	Landing page branded T2C Shift Organizer (clear that it’s an internal tool).
	•	Two portals:
	•	/admin — admin dashboard placeholder.
	•	/staff — staff dashboard placeholder (with availability selector prototype you can extend).
	•	Separate login pages:
	•	/admin/login — posts role="admin" to backend.
	•	/staff/login — posts role="staff" to backend.
	•	Redirection after login (admin → /admin, staff → /staff).
	•	Page protection (MVP) using localStorage token + role checks; simple Logout mechanism.

The MVP intentionally uses a fake login token to let you validate UX fast. Swapping to real, secure auth is on the roadmap below.

⸻

4) Why we picked these tools
	•	Flask: Fast to stand up REST APIs, tiny footprint, easy for MVP.
	•	SQLAlchemy + SQLite: Clean ORM with a zero-config DB for local dev; upgrade path to Postgres/MySQL later.
	•	Flask-CORS: Enables secure cross-origin calls from the Next.js dev server.
	•	Next.js (TypeScript): Modern React framework with file-system routing, great DX, production-ready.
	•	Tailwind CSS: Rapid, consistent styling with a simple green/white theme.
	•	LocalStorage (MVP): Dead simple client-side session placeholder. Will move to HttpOnly cookies/JWT later.

⸻

5) Project structure

shift-organizer/
├─ backend/
│  ├─ app.py                 # Flask app: routes, CORS, login (MVP)
│  ├─ database.py            # SQLAlchemy engine, Base, Session factory
│  └─ models/
│     ├─ user.py             # User model (id, name/email, role)
│     └─ shift.py            # Shift model (id, user_id, date, shift_type)
│
└─ frontend/
   ├─ app/
   │  ├─ page.tsx            # Landing page with Login entry point
   │  ├─ admin/
   │  │  ├─ page.tsx         # Admin dashboard (protected)
   │  │  └─ login/
   │  │     └─ page.tsx      # Admin login form
   │  └─ staff/
   │     ├─ page.tsx         # Staff dashboard (protected)
   │     └─ login/
   │        └─ page.tsx      # Staff login form
   ├─ public/                # Static assets
   ├─ package.json
   └─ tailwind / global.css  # Tailwind setup + theme


⸻

6) Data model (current)

User

field	type	notes
id	int	PK
name	string	used as email in MVP
role	string	"admin" or "staff"

Shift

field	type	notes
id	int	PK
user_id	int	FK → users.id
date	DateTime	shift date/time
shift_type	string	"morning" | "evening" | "night"

For full auth later, add email and password_hash to User.

⸻

7) API (current MVP)

GET /

Health check.

POST /login

Body:

{ "email": "admin@example.com", "password": "adminpass", "role": "admin" }

Response (MVP):

{ "message": "Login successful", "token": "fake-token-admin-admin@example.com", "role": "admin" }

In MVP we use an in-memory users dict in app.py for quick testing. We’ll later replace with DB users + hashed passwords + HttpOnly cookies.

(Seed CRUD – optional/dev)
	•	GET /users — list users
	•	POST /users — create user { "name": "Daniel", "role": "admin" }
	•	GET /shifts — list shifts
	•	POST /shifts — create shift { "user_id": 1, "date": "...", "shift_type": "morning" }

⸻

8) Frontend pages (current)
	•	/ — Landing page (clear “T2C Shift Organizer”, single Login entry).
	•	/admin/login — Admin login form → posts to /login with role="admin".
	•	/staff/login — Staff login form → posts to /login with role="staff".
	•	/admin — Protected admin dashboard (placeholder; shows Logout).
	•	/staff — Protected staff dashboard (placeholder; can be extended with a simple availability calendar and “Save Availability”).

Protection (MVP):
	•	On dashboard mount, we check localStorage.token and localStorage.role.
	•	If missing or role mismatch → redirect to the appropriate /admin/login or /staff/login.
	•	Logout clears localStorage and redirects home.

This is intentionally simple to speed iteration. Proper auth will move to secure cookies.

⸻

9) How to run locally

Prerequisites
	•	Python 3.9+
	•	Node 18+ and npm
	•	VS Code (optional but recommended)

Backend

cd backend
python -m venv .venv
source .venv/bin/activate           # Windows: .venv\Scripts\activate
pip install flask flask-cors SQLAlchemy
python app.py

	•	Runs at http://127.0.0.1:5000
	•	Ensure app.py has a fake users dict like:

users = {
    "admin@example.com": {"password": "adminpass", "role": "admin"},
    "staff@example.com": {"password": "staffpass", "role": "staff"},
}



Frontend

cd frontend
npm install
npm run dev

	•	Opens at http://localhost:3000

Test flow
	1.	Visit http://localhost:3000/admin/login
	•	Email: admin@example.com / Password: adminpass
	2.	Visit http://localhost:3000/staff/login
	•	Email: staff@example.com / Password: staffpass
	3.	On success you’re redirected to /admin or /staff.

⸻

10) Build history (what we did step-by-step)
	1.	Workspace setup & VS Code CLI fix
	•	Encountered EACCES: permission denied, unlink '/usr/local/bin/code'.
	•	Fixed by installing VS Code via Homebrew (brew install --cask visual-studio-code) and ensuring /usr/local/bin/code symlink points to the app binary. (Avoids macOS App Translocation issues.)
	2.	Backend scaffold
	•	Created backend/ with app.py, database.py, and models/.
	•	Installed flask, flask-cors, SQLAlchemy.
	•	Fixed import errors (from flask import Flask instead of flask) and CORS not defined by importing from flask_cors import CORS.
	•	Added / and /ping health routes.
	•	Created User and Shift SQLAlchemy models.
	•	Created initial /users and /shifts routes (MVP CRUD).
	3.	Frontend scaffold
	•	Used create-next-app with TypeScript and Tailwind.
	•	Resolved directory conflicts by letting Next create a fresh frontend/ (didn’t reuse an existing src).
	•	Built a simple landing page under T2C Shift Organizer branding (green/white).
	4.	Portals
	•	Created /admin and /staff pages with clean, modern Tailwind UI.
	•	Staff page included a basic “availability selection” concept (prototype).
	5.	Authentication (Option 2 – two portals)
	•	Decided on separate login pages: /admin/login and /staff/login.
	•	Implemented MVP login in Flask that checks email, password, and role and returns a fake token.
	•	Wired frontend forms to call the login route and redirect on success.
	•	Added client-side protection (check localStorage token + role) and Logout.
	6.	Cleanups
	•	Removed unreachable code in app.py (grayed out duplicate /login), keeping a single, clear MVP path.
	•	Tweaked global styles and component copy to make it obvious this is an internal shift organizer, not the public T2C site.

⸻

11) What’s left (roadmap with priorities)

A) Authentication & Security (near-term)
	•	Replace fake login with real DB users:
	•	Add email and password_hash to User.
	•	Use bcrypt to hash passwords.
	•	Add registration/seed scripts or admin-only user management.
	•	Use HttpOnly secure cookies or JWT with refresh tokens (no localStorage for tokens).
	•	Server-side guards on protected routes (reject unauthenticated requests).

B) Availability & Leave (core workflows)
	•	Create availability table & endpoints:
	•	POST /availability (dates available), GET /availability?user_id=…
	•	Create leave_requests table & endpoints:
	•	POST /leave, GET /leave, PATCH /leave/:id (approve/deny)
	•	Wire staff UI calendar to real endpoints.
	•	Admin views to list availability + leave by date/user/location.

C) Scheduling Engine v1
	•	Define constraints (per-shift headcount, roles, rest periods).
	•	Implement a greedy or rule-based assignment (fast MVP).
	•	Optionally try OR-Tools (CP-SAT) / PuLP for optimization when ready.
	•	Expose POST /generate-schedule and GET /schedule?from=..&to=...
	•	Admin “Generate Schedule” button + review UI + publish.

D) UX & Usability
	•	Calendar components (month/week views), drag-drop edits.
	•	Shift swap requests with approval flow.
	•	Notifications (email/SMS/WhatsApp) for published or changed shifts.
	•	Mobile responsive polish.

E) Ops & DevEx
	•	.env configuration for secrets (Flask secret key, DB URL).
	•	Logging/monitoring, error reporting.
	•	Dockerize backend & frontend; production deploy (Render/Fly.io/Vercel).
	•	Basic tests (pytest for backend, Playwright/RTL for frontend).

⸻

12) Known limitations (MVP reality)
	•	Tokens stored in localStorage (not secure; use only for local dev).
	•	/login uses an in-memory users dict — not persistent.
	•	Availability & leave are not persisted yet (UI prototypes only).
	•	No role-based authorization enforced at the API layer yet.
	•	No scheduler/optimizer yet (admin assigns manually for now).

⸻

13) Troubleshooting notes (from this build)
	•	code command not found / EACCES in /usr/local/bin/code:
	•	Install VS Code via Homebrew and let it manage the CLI symlink.
	•	ModuleNotFoundError: No module named 'backend':
	•	Run from the correct directory (cd backend) and use relative imports (from database import …, from models.user import User).
	•	ImportError: cannot import name 'flask' from 'flask':
	•	Use from flask import Flask (capital F, class), not from flask import flask.
	•	CORS issues:
	•	Ensure from flask_cors import CORS and CORS(app) are set.
	•	jsonify not defined:
	•	Import with from flask import jsonify.

⸻

14) Example snippets (current state)

Flask login (MVP):

# app.py (excerpt)
from flask import Flask, request, jsonify
from flask_cors import CORS

app = Flask(__name__)
CORS(app)

users = {
    "admin@example.com": {"password": "adminpass", "role": "admin"},
    "staff@example.com": {"password": "staffpass", "role": "staff"},
}

@app.route("/login", methods=["POST"])
def login():
    data = request.json
    email = data.get("email")
    password = data.get("password")
    role = data.get("role")

    user = users.get(email)
    if user and user["password"] == password and user["role"] == role:
        return jsonify({
            "message": "Login successful",
            "token": f"fake-token-{role}-{email}",
            "role": role
        }), 200
    return jsonify({"error": "Invalid credentials"}), 401

@app.route("/")
def home():
    return jsonify({"message": "Shift Organizer API running!"})

Protect a page (Next.js, client-side MVP):

// app/admin/page.tsx (excerpt)
"use client";
import { useEffect } from "react";
import { useRouter } from "next/navigation";

export default function AdminDashboard() {
  const router = useRouter();

  useEffect(() => {
    const token = localStorage.getItem("token");
    const role = localStorage.getItem("role");
    if (!token || role !== "admin") router.push("/admin/login");
  }, [router]);

  // ...
}

Logout (client):

<button
  onClick={() => {
    localStorage.removeItem("token");
    localStorage.removeItem("role");
    window.location.href = "/";
  }}
  className="px-4 py-2 bg-red-500 text-white rounded"
>
  Logout
</button>


⸻

15) Where we are now & what’s next

You now have:
	•	A working landing page that clearly brands this as T2C Shift Organizer.
	•	Separate Admin and Staff login pages wired to the backend.
	•	Post-login redirects to /admin and /staff.
	•	Basic page protection and logout.
	•	Initial data models and API scaffolding.

Immediate next steps I recommend:
	1.	Replace fake login with real DB users (email, password_hash).
	2.	Implement Availability endpoints + wire the Staff calendar to save/load.
	3.	Implement Leave Request endpoints + Admin approval UI.
	4.	Build Generate Schedule (v1) button and route (start with greedy assignment).
	5.	Harden auth with HttpOnly cookies and server-side guards.

                                                        
                                                        
                                                        PSA 

Although this MVP is branded as T2C Shift Organizer (because T2C is my company and I used it as the working example), the system is fully adaptable.

I can build and tailor this shift management platform for any company, team, or organization that needs:
	•	Automated scheduling
	•	Staff availability tracking
	•	Leave management
	•	Fair and compliant shift assignment

From small businesses to large enterprises, the organizer can be customized to fit unique rules, workflows, and industry needs.
