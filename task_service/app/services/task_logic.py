from sqlalchemy.orm import Session
from task_service.app.services.user_client import UserClient as client
import task_service.app.task_repo as repo

async def create_task(user_name: str, task_name: str, is_complete: bool, db: Session):
    if repo.get_task(task_name, db):
        return {"success": False, "message": "Task already exists."}
    if task_name.strip() is None or user_name.strip() is None:
        return {"success": False, "message": "Name cannot be empty."}
    await client.validate_user(user_name)
    result = repo.create_task(user_name, task_name, is_complete, db)
    if not result:
        return {"success": False, "message": "User not created."}
    return {"success": True, "data": result}

async def get_task(username: str, name: str, db: Session):
    if name.strip() is None or username.strip() is None:
        return {"success": False, "message": "Name cannot be empty."}
    await client.validate_user(username)
    result = repo.get_task(name, db)
    if not result:
        return {"success": False, "message": "User not created."}
    return {"success": True, "data": result}

def task_completion(name: str, db: Session):
    if name.strip() is None:
        return {"success": False, "message": "Name cannot be empty."}
    if not repo.validate_completion(name, db):
        result = repo.task_completion(name, db)
        return {"success": True, "data": result}
    return {"success": False, "message": "Task is already completed."}

def delete_task(name: str, db: Session):
    if name.strip() is None:
        return {"success": False, "message": "Name cannot be empty."}
    if repo.get_task(name, db):
        if repo.validate_completion(name, db):
            result = repo.delete_task(name,db)
            return {"success": True, "data": result}
        else : return {"success": False, "message": "Task is not completed."}
    return {"success": False, "message": "Task not found."}