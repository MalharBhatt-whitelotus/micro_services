from sqlalchemy.orm import Session

from task_service.app.models import Task

def create_task(user_name:str ,task_name: str, is_complete: bool, db:Session):
    task = Task(task_name=task_name, user_name=user_name, is_complete=is_complete)
    db.add(task)
    db.commit()
    db.refresh(task)
    return task

def get_task(task_name: str, db: Session):
    task = db.query(Task).filter(Task.task_name == task_name).first()
    return task

def validate_completion(task_name: str, db: Session):
    task = db.query(Task).filter(Task.task_name == task_name).first()
    if task.is_complete == True:
        return True
    return False

def task_completion(task_name: str, db: Session):
    task = db.query(Task).filter(Task.task_name == task_name).first()
    task.is_complete = True
    db.commit()
    db.refresh(task)
    return task

def delete_task(task_name: str, db: Session):
    task = db.query(Task).filter(Task.task_name == task_name).first()
    db.delete(task)
    db.commit()
    return task