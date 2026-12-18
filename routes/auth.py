from fastapi import APIRouter, Form, Depends, HTTPException, Response, Request
from fastapi.templating import Jinja2Templates
from fastapi.responses import RedirectResponse
from sqlalchemy.orm import Session
from database import SessionLocal
from dependencies import get_db
from models import User
from pwdlib import PasswordHash
import jwt
from datetime import datetime, timedelta, timezone

router = APIRouter()

templates = Jinja2Templates(
    directory="templates"
)

password_hash = PasswordHash.recommended()

SECRET_KEY = "notenest_secret_key"
ALGORITHM = "HS256"
ACCESS_TOKEN_EXPIRE_MINUTES = 30

@router.get("/register")
def register(req: Request):
    return templates.TemplateResponse(
        request=req,
        name="register.html"
    )

@router.post("/register")
def register_user(
    username: str = Form(),
    email: str = Form(),
    password: str = Form(),
    confirm_password: str = Form(),
    db: Session = Depends(get_db)
):
    if password != confirm_password:
        raise HTTPException(
            status_code=400,
            detail="Passwords do not match"
        )
    existing_user = db.query(User).filter(
        (User.username == username) |
        (User.email == email)
    ).first()
    if existing_user:
        raise HTTPException(
            status_code=400,
            detail="Username or email already exists"
        )
    hashed_password = password_hash.hash(password)
    new_user = User(
        username=username,
        email=email,
        password=hashed_password
    )
    db.add(new_user)
    db.commit()
    db.refresh(new_user)
    return RedirectResponse(
        url="/login",
        status_code=303
    )

@router.get("/login")
def login_page(req: Request):
    return templates.TemplateResponse(
        request=req,
        name="login.html"
    )

@router.post("/login")
def login_user(
    response: Response,
    username: str = Form(),
    password: str = Form(),
    db: Session = Depends(get_db)
):
    user = db.query(User).filter(
        User.username == username
    ).first()
    if not user:
        raise HTTPException(
            status_code=404,
            detail="User not found"
        )
    if not password_hash.verify(password, user.password):
        raise HTTPException(
            status_code=401,
            detail="Invalid password"
        )
    expire_time = datetime.now(timezone.utc) + timedelta(
        minutes=ACCESS_TOKEN_EXPIRE_MINUTES
    )
    payload = {
        "sub": user.username,
        "exp": expire_time
    }
    token = jwt.encode(
        payload,
        SECRET_KEY,
        algorithm=ALGORITHM
    )
    response = RedirectResponse(
        url="/dashboard",
        status_code=303
    )
    response.set_cookie(
        key="access_token",
        value=token,
        httponly=True,
        max_age=ACCESS_TOKEN_EXPIRE_MINUTES * 60,
        samesite="lax",
        secure=False
    )
    return response

@router.get("/logout")
def logout(response: Response):
    response = RedirectResponse(
        url="/login",
        status_code=303
    )
    response.delete_cookie(
        key="access_token"
    )
    return response