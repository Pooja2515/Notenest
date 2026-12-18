import jwt
from fastapi import Request, Depends
from sqlalchemy.orm import Session
from database import SessionLocal
from models import User

SECRET_KEY = "notenest_secret_key"
ALGORITHM = "HS256"


def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


def get_logged_user(
    request: Request,
    db: Session = Depends(get_db)
):
    token = request.cookies.get("access_token")
    if not token:
        return None
    try:
        payload = jwt.decode(
            token,
            SECRET_KEY,
            algorithms=[ALGORITHM]
        )
        username = payload.get("sub")
        if not username:
            return None
    except jwt.InvalidTokenError:
        return None
    user = db.query(User).filter(
        User.username == username
    ).first()
    return user