# backend/app.py
import os
from datetime import datetime, timedelta
from typing import Optional

import jwt
from passlib.hash import pbkdf2_sha256
from flask import Flask, request, jsonify
from flask_cors import CORS

from database import Base, engine, SessionLocal, get_db
from models.user import User
from models.shift import Shift

# =========================
# Config
# =========================
JWT_SECRET = os.environ.get("JWT_SECRET", "dev-secret-change-me")
JWT_ALGORITHM = "HS256"
ACCESS_TOKEN_EXPIRE_MINUTES = 60 * 24  # 1 day (change to suit)

# =========================
# App + DB init
# =========================
app = Flask(__name__)
CORS(app)

Base.metadata.create_all(bind=engine)



# Helper: DB session
def db_session():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

# Helper: password hash & verify
def hash_password(password: str) -> str:
    return pbkdf2_sha256.hash(password)

def verify_password(hash: str, password: str) -> bool:
    try:
        return pbkdf2_sha256.verify(password, hash)
    except Exception:
        return False

# Helper: create JWT
def create_access_token(subject: int, role: str, expires_delta: Optional[timedelta] = None) -> str:
    now = datetime.utcnow()
    exp = now + (expires_delta if expires_delta else timedelta(minutes=ACCESS_TOKEN_EXPIRE_MINUTES))
    payload = {"sub": subject, "role": role, "iat": now.timestamp(), "exp": exp.timestamp()}
    token = jwt.encode(payload, JWT_SECRET, algorithm=JWT_ALGORITHM)
    # PyJWT returns string
    return token

# Helper: read token & get user
def get_current_user_from_header():
    auth = request.headers.get("Authorization", None)
    if not auth:
        return None, "Missing Authorization header"
    parts = auth.split()
    if len(parts) != 2 or parts[0].lower() != "bearer":
        return None, "Invalid Authorization header"
    token = parts[1]
    try:
        payload = jwt.decode(token, JWT_SECRET, algorithms=[JWT_ALGORITHM])
        user_id = int(payload.get("sub"))
    except jwt.ExpiredSignatureError:
        return None, "Token expired"
    except Exception as e:
        return None, f"Invalid token: {str(e)}"
    # fetch user
    db = next(db_session())
    user = db.query(User).filter(User.id == user_id).first()
    return user, None

# Helper: user to dict (exclude password)
def user_to_dict(u: User):
    return {"id": u.id, "name": u.name, "email": u.email, "role": u.role}

# =========================
# Routes
# =========================

@app.route("/")
def home():
    return jsonify({"message": "Shift Organizer API running!"})

@app.route("/ping", methods=["GET"])
def ping():
    return jsonify({"message": "pong"}), 200

# --------- AUTH ---------
@app.route("/register", methods=["POST"])
def register():
    """
    POST /register
    { "name": "...", "email": "...", "password": "...", "role": "admin"|"staff" }
    """
    db = next(db_session())
    data = request.get_json() or {}
    name = data.get("name")
    email = data.get("email")
    password = data.get("password")
    role = data.get("role", "staff")

    if not name or not email or not password:
        return jsonify({"error": "name, email and password are required"}), 400

    # check existing
    existing = db.query(User).filter(User.email == email).first()
    if existing:
        return jsonify({"error": "User with that email already exists"}), 400

    new_user = User(
        name=name.strip(),
        email=email.strip().lower(),
        password_hash=hash_password(password),
        role=role,
    )
    db.add(new_user)
    db.commit()
    db.refresh(new_user)
    return jsonify({"user": user_to_dict(new_user)}), 201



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

    
@app.route("/me", methods=["GET"])
def me():
    user, err = get_current_user_from_header()
    if err:
        return jsonify({"error": err}), 401
    return jsonify({"user": user_to_dict(user)}), 200

# --------- USERS (safe) ---------
@app.route("/users", methods=["GET"])
def get_users():
    db = next(db_session())
    users = db.query(User).all()
    return jsonify([user_to_dict(u) for u in users])

# optional: admin can create user via /users POST (if you want)
@app.route("/users", methods=["POST"])
def add_user():
    db = next(db_session())
    data = request.get_json() or {}
    name = data.get("name")
    email = data.get("email")
    password = data.get("password", "changeme")  # default if not provided
    role = data.get("role", "staff")
    if not name or not email:
        return jsonify({"error": "name and email required"}), 400
    existing = db.query(User).filter(User.email == email.strip().lower()).first()
    if existing:
        return jsonify({"error": "user exists"}), 400
    u = User(name=name.strip(), email=email.strip().lower(), password_hash=hash_password(password), role=role)
    db.add(u)
    db.commit()
    db.refresh(u)
    return jsonify({"user": user_to_dict(u)}), 201

# --------- SHIFTS (unchanged) ---------
from datetime import datetime
@app.route("/shifts", methods=["GET"])
def get_shifts():
    db = next(db_session())
    shifts = db.query(Shift).all()
    result = []
    for s in shifts:
        result.append({
            "id": s.id,
            "user_id": s.user_id,
            "date": s.date.isoformat() if s.date else None,
            "shift_type": s.shift_type
        })
    return jsonify(result)

@app.route("/shifts", methods=["POST"])
def add_shift():
    db = next(db_session())
    data = request.get_json() or {}
    try:
        date = datetime.fromisoformat(data["date"])
    except Exception:
        return jsonify({"error": "Invalid date format. Use ISO like 2025-09-02T08:00:00"}), 400
    new_shift = Shift(user_id=data.get("user_id"), date=date, shift_type=data.get("shift_type", "shift"))
    db.add(new_shift)
    db.commit()
    db.refresh(new_shift)
    return jsonify({
        "id": new_shift.id,
        "user_id": new_shift.user_id,
        "date": new_shift.date.isoformat(),
        "shift_type": new_shift.shift_type
    }), 201

@app.route("/login", methods=["POST"])
def login():
    db: Session = next(get_db())
    data = request.get_json()

    email = data.get("email")
    password = data.get("password")
    role = data.get("role")  # "admin" or "staff"

    user = db.query(User).filter(User.name == email, User.role == role).first()

    if not user:
        return jsonify({"error": "Invalid credentials"}), 401

    # for MVP, skip password hashing
    if user.name == email and password == "password123":  # test password
        return jsonify({
            "message": "Login successful",
            "id": user.id,
            "role": user.role
        })
    return jsonify({"error": "Invalid credentials"}), 401


@app.route("/")
def home():
    return jsonify({"message": "Shift Organizer API running!"})

# =========================
# Run
# =========================
if __name__ == "__main__":
    # Helpful dev message
    print("JWT_SECRET (first 8 chars):", (JWT_SECRET or "")[:8])
    app.run(debug=True)