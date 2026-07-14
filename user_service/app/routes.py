from fastapi import APIRouter, HTTPException, status, Depends 
from sqlalchemy.orm import Session

from user_service.app.database import get_db
from user_service.app.schemas import UserRequest, UserRespond
import user_service.app.user_logic as logic

user_router = APIRouter(prefix="/user", tags=["users"])

@user_router.post("/create", response_model=UserRespond)
def create_user(request:UserRequest, name: str, phone_number: int, db:Session = Depends(get_db)):
    result = logic.create_user(name, phone_number, db)
    if not result["success"]:
        raise HTTPException(status_code = status.HTTP_422_UNPROCESSABLE_CONTENT, detail = result["message"])
    return result["data"]

@user_router.get("/validate_user")
def validate_user(name:str, db: Session = Depends(get_db)):
    result = logic.validate_user(name, db)
    if not result["success"]:
        raise HTTPException(status_code = status.HTTP_404_NOT_FOUND, detail = result["message"])
    return result["data"]

@user_router.get("/get_user", response_model=UserRespond)
def get_user(name: str, db: Session = Depends(get_db)):
    result = logic.get_user(name, db)
    if not result["success"]:
        raise HTTPException(status_code = status.HTTP_404_NOT_FOUND, detail = result["message"])
    return result["data"]

@user_router.delete("/delete_user")
def delete_user(name: str, phone_number: int, db: Session = Depends(get_db)):
    result = logic.delete_user(name, phone_number, db)
    if not result["success"]:
        raise HTTPException(status_code = status.HTTP_409_CONFLICT, detail = result["message"])
    return result["data"]