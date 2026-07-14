from sqlalchemy.orm import Session

import task_service.app.task_repo as repo

def create_task(name: str, is_complete: bool, db: Session):
    if name.strip() is None:
        return {"success": False, "message": "Name cannot be empty."}
    result = repo.create_task(name, is_complete, db)
    if not result:
        return {"success": False, "message": "User not created."}
    return {"success": True, "data": result}

def get_task(name: str, db: Session):
    if name.strip() is None:
        return {"success": False, "message": "Name cannot be empty."}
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