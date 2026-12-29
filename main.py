import os, time, hashlib, secrets, jwt
from fastapi import FastAPI, HTTPException, Depends, Header
from fastapi.responses import FileResponse
from pydantic import BaseModel
from sqlalchemy import create_engine, Column, String, JSON
from sqlalchemy.orm import declarative_base, Session

engine = create_engine(os.getenv("DATABASE_URL", "sqlite:///tiffiniq.db"))
SECRET = os.getenv("JWT_SECRET") or secrets.token_hex(32)
ROLES = ("admin", "manager", "analyst")
Base = declarative_base()

class User(Base):
    __tablename__ = "users"
    username = Column(String(50), primary_key=True)
    password = Column(String(200), nullable=False)
    role = Column(String(20), nullable=False)

class Order(Base):
    __tablename__ = "orders"
    order_id = Column(String(50), primary_key=True)
    data = Column(JSON, nullable=False)

def hash_pw(p, salt=None):
    salt = salt or secrets.token_hex(16)
    return salt + "$" + hashlib.pbkdf2_hmac("sha256", p.encode(), salt.encode(), 200_000).hex()

Base.metadata.create_all(engine)
with Session(engine) as s:
    if not s.get(User, "admin"):
        pw = os.getenv("ADMIN_PASSWORD") or secrets.token_urlsafe(9)
        s.add(User(username="admin", password=hash_pw(pw), role="admin")); s.commit()
        print(f"\n*** First run. Login: admin / {pw} ***\n", flush=True)

if os.getenv("ADMIN_PASSWORD"):
    with Session(engine) as s:
        s.merge(User(username="admin", password=hash_pw(os.getenv("ADMIN_PASSWORD")), role="admin"))
        s.commit()
app = FastAPI(title="TiffinIQ")

class Login(BaseModel):
    username: str
    password: str

class NewUser(Login):
    role: str

def current(authorization: str = Header("")):
    try:
        name = jwt.decode(authorization.removeprefix("Bearer "), SECRET, algorithms=["HS256"])["sub"]
    except jwt.PyJWTError:
        raise HTTPException(401, "Please log in again")
    with Session(engine) as s:
        u = s.get(User, name)
        if not u:
            raise HTTPException(401, "Please log in again")
        return {"username": u.username, "role": u.role}

def allow(*roles):
    def check(u=Depends(current)):
        if u["role"] not in roles:
            raise HTTPException(403, "Your role cannot do this")
        return u
    return check

@app.post("/api/login")
def login(b: Login):
    with Session(engine) as s:
        u = s.get(User, b.username)
        if not u or not secrets.compare_digest(u.password, hash_pw(b.password, u.password.split("$")[0])):
            raise HTTPException(401, "Wrong username or password")
        return {"token": jwt.encode({"sub": u.username, "exp": int(time.time()) + 8 * 3600}, SECRET, "HS256"), "role": u.role}

@app.post("/api/users")
def add_user(b: NewUser, _=Depends(allow("admin"))):
    if b.role not in ROLES or not b.username.strip() or len(b.password) < 8:
        raise HTTPException(400, "Need a username, a valid role and a password of 8+ characters")
    with Session(engine) as s:
        if s.get(User, b.username):
            raise HTTPException(400, "User already exists")
        s.add(User(username=b.username, password=hash_pw(b.password), role=b.role)); s.commit()
    return {"ok": True}

@app.get("/api/orders")
def get_orders(_=Depends(current)):
    with Session(engine) as s:
        return [o.data for o in s.query(Order)]

@app.put("/api/orders")
def save_orders(rows: list[dict], _=Depends(allow("admin", "analyst"))):
    ids = [str(r.get("order_id", "")).strip() for r in rows]
    if not all(ids) or len(ids) != len(set(ids)):
        raise HTTPException(400, "Order IDs must be present and unique")
    with Session(engine) as s, s.begin():
        s.query(Order).delete()
        s.add_all(Order(order_id=i, data=r) for i, r in zip(ids, rows))
    return {"saved": len(rows)}

@app.get("/")
def home():
    return FileResponse("static/login.html")

@app.get("/dashboard")
def dashboard():
    return FileResponse("static/dashboard.html")

