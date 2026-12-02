from fastapi import APIRouter


router = APIRouter(tags=["auth"])

@router.post("/login")
def login():
    pass