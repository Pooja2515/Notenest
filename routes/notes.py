from fastapi import APIRouter, Request, Form, Depends
from fastapi.templating import Jinja2Templates
from fastapi.responses import RedirectResponse
from sqlalchemy.orm import Session

from dependencies import get_db, get_logged_user
from models import User, Note

router = APIRouter()

templates = Jinja2Templates(
    directory="templates"
)

@router.get("/notes")
def view_notes(
    req: Request,
    db: Session = Depends(get_db),
    user: User = Depends(get_logged_user)
):
    if not user:
        return RedirectResponse("/login", status_code=303)
    notes = db.query(Note).filter(
        Note.user_id == user.id
    ).all()
    return templates.TemplateResponse(
        request=req,
        name="notes.html",
        context={"user": user, "notes": notes}
    )

@router.post("/notes")
def create_note(
    title: str = Form(),
    description: str = Form(),
    db: Session = Depends(get_db),
    user: User = Depends(get_logged_user)
):
    if not user:
        return RedirectResponse("/login", status_code=303)

    new_note = Note(
        title=title,
        description=description,
        user_id=user.id
    )
    db.add(new_note)
    db.commit()
    return RedirectResponse("/notes", status_code=303)

@router.post("/notes/{note_id}/update")
def update_note(
    note_id: int,
    title: str = Form(),
    description: str = Form(),
    db: Session = Depends(get_db),
    user: User = Depends(get_logged_user)
):
    if not user:
        return RedirectResponse("/login", status_code=303)
    note = db.query(Note).filter(
        Note.id == note_id,
        Note.user_id == user.id
    ).first()
    if note:
        note.title = title
        note.description = description
        db.commit()
    return RedirectResponse("/notes", status_code=303)

@router.post("/notes/{note_id}/delete")
def delete_note(
    note_id: int,
    db: Session = Depends(get_db),
    user: User = Depends(get_logged_user)
):
    if not user:
        return RedirectResponse("/login", status_code=303)
    note = db.query(Note).filter(
        Note.id == note_id,
        Note.user_id == user.id
    ).first()
    if note:
        db.delete(note)
        db.commit()
    return RedirectResponse("/notes", status_code=303)