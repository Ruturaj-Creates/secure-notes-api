from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from database import get_db
from models import Note, User
from schemas import NoteCreate
from auth import get_current_user

router = APIRouter(
    prefix="/notes",
    tags=["Notes"]
)

@router.post("/")
def create_note(
    note: NoteCreate,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):

    new_note = Note(
        title=note.title,
        content=note.content,
        owner_id=current_user.id
    )

    db.add(new_note)
    db.commit()
    db.refresh(new_note)

    return new_note

@router.get("/")
def get_notes(
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):

    notes = db.query(Note).filter(
        Note.owner_id == current_user.id
    ).all()

    return notes

@router.put("/{note_id}")
def update_note(
    note_id: int,
    note: NoteCreate,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):

    db_note = db.query(Note).filter(
        Note.id == note_id,
        Note.owner_id == current_user.id
    ).first()

    if not db_note:
        return {"message": "Note not found"}

    db_note.title = note.title
    db_note.content = note.content

    db.commit()

    return {"message": "Note updated"}

@router.delete("/{note_id}")
def delete_note(
    note_id: int,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):

    db_note = db.query(Note).filter(
        Note.id == note_id,
        Note.owner_id == current_user.id
    ).first()

    if not db_note:
        return {"message": "Note not found"}

    db.delete(db_note)
    db.commit()

    return {"message": "Note deleted"}