from fastapi import FastAPI

from user_service.app.routes import user_router
from user_service.app.database import engine, Base

Base.metadata.create_all(bind=engine)

app = FastAPI()
app.include_router(user_router)