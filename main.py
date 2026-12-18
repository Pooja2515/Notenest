from fastapi import FastAPI, Request, Depends
from fastapi.templating import Jinja2Templates
from database import Base, engine
from dependencies import get_logged_user
from fastapi.responses import RedirectResponse
from routes.auth import router
from models import User, Note
from routes.notes import router as notes_router

app = FastAPI()

app.include_router(router)
app.include_router(router)
app.include_router(notes_router)

templates = Jinja2Templates(
    directory="templates"
)

Base.metadata.create_all(bind=engine)

@app.get("/")
def home(req: Request):
    access_token = req.cookies.get("access_token")
    return templates.TemplateResponse(
        request=req,
        name="home.html",
        context={
            "access_token": access_token
        }
    )


@app.get("/dashboard")
def dashboard(
    req: Request,
    user: User = Depends(get_logged_user)
):
    if not user:
        return RedirectResponse(
            url="/login",
            status_code=303
        )
    return templates.TemplateResponse(
        request=req,
        name="dashboard.html",
        context={
            "user": user
        }
    )


@app.get("/profile")
def profile(
    req: Request,
    user: User = Depends(get_logged_user)
):
    if not user:
        return RedirectResponse(
            url="/login",
            status_code=303
        )
    return templates.TemplateResponse(
        request=req,
        name="profile.html",
        context={
            "user": user
        }
    )