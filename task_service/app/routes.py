from sqlalchemy.orm import Session
from fastapi import APIRouter, HTTPException, status, Depends

from task_service.app.database import get_db
from task_service.app.services import task_logic as logic
from task_service.app.schemas import TaskRequest,TaskResponse
"""
create task
get task
task completion
delete task
"""
task_router = APIRouter(prefix = "/task", tags = ["tasks"])

@task_router.post("/create", response_model = TaskResponse)
async def create_task(request: TaskRequest, task_name: str, user_name: str, is_complete: bool | None = False ,db: Session = Depends(get_db)):
    result = await logic.create_task(user_name, task_name, is_complete, db)
    if not result["success"]:
        raise HTTPException(status_code = status.HTTP_409_CONFLICT, detail = result["message"])
    return result["data"]

@task_router.get("/get", response_model = TaskResponse)
async def get_task(username: str, task_name: str, db: Session = Depends(get_db)):
    result = await logic.get_task(username,task_name, db)
    if not result["success"]:
        raise HTTPException(status_code = status.HTTP_404_NOT_FOUND, detail = result["message"])
    return result["data"]

@task_router.patch("/complete", response_model = TaskResponse)
def task_completion(name: str, db: Session = Depends(get_db)):
    result = logic.task_completion(name, db)
    if not result["success"]:
        raise HTTPException(status_code=status.HTTP_409_CONFLICT)
    return result["data"]

@task_router.delete("/delete", response_model = TaskResponse)
def delete_task(name: str, db: Session = Depends(get_db)):
    result = logic.delete_task(name, db)
    if not result["success"]:
        raise HTTPException(status_code=status.HTTP_409_CONFLICT, detail = result["message"])
    return result["data"]