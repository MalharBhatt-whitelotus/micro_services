from sqlalchemy.orm import Session

from task_service.app.models import Task

def create_task(name: str, is_complete: bool, db:Session):
    task = Task(name=name, is_complete=is_complete)
    db.add(task)
    db.commit()
    db.refresh(task)
    return task

def get_task(name: str, db: Session):
    task = db.query(Task).filter(Task.name == name).first()
    return task

def validate_completion(name: str, db: Session):
    task = db.query(Task).filter(Task.name == name).first()
    if task.is_complete == True:
        return True
    return False

def task_completion(name: str, db: Session):
    task = db.query(Task).filter(Task.name == name).first()
    task.is_complete = True
    db.commit()
    db.refresh(task)
    return task

def delete_task(name: str, db: Session):
    task = db.query(Task).filter(Task.name == name).first()
    db.delete(task)
    db.commit()
    return task