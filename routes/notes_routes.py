from fastapi import APIRouter

router = APIRouter()


@router.get("/test-notes")
def test_notes():
    return {"message": "Notes route working"}