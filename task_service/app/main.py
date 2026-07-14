from fastapi import FastAPI

from task_service.app.routes import task_router
from task_service.app.database import engine, Base

Base.metadata.create_all(bind=engine)

app = FastAPI()
app.include_router(task_router)