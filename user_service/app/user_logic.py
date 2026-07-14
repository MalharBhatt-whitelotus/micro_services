from sqlalchemy.orm import Session
import user_service.app.user_repo as repo
def create_user(name: str, phone_number: int, db: Session):
    if name.strip() is None:
        return {"success": False, "message": "Name cannot be empty."}
    if phone_number < 0 :
        return {"success": False, "message": "Phone number cannot be empty."}
    
    result = repo.create_user(name,phone_number,db)
    if not result:
        return {"success": False, "message":"Failed to create a user."}
    return {"success": True, "data": result}

def validate_user(name: str, db: Session):
    if name.strip() is None:
        return {"success": False, "message": "Name cannot be empty."}
    result = repo.validate_user(name, db)
    if not result:
        return {"success": False, "message": "User not found."}
    return {"success": True, "data": result}

def get_user(name: str, db: Session):
    if name.strip() is None:
        return{"success": False, "message": "Name cannot be empty."}
    result = repo.get_user(name, db)
    if not result:
        return {"success": False, "message": "User not Found."}
    return {"success": True, "data": result}

def delete_user(name: str, phone_number: int, db: Session):
    if name.strip() is None:
        return {"success": False, "message": "Name cannot be empty."}
    if phone_number < 0 :
        return {"success": False, "message": "Phone number cannot be empty."}
    if repo.validate_user(name,db):
        if repo.check_user(name, phone_number, db):
            result = repo.delete_user(name, db)
            if not result:
                return {"success": False, "message": "User not deleted."}
            return {"success": True, "data": result}
    return {"success": False, "message": "Wrong User Information."}