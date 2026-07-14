from sqlalchemy import Column, String, Integer, Boolean
from task_service.app.database import Base
class Task(Base):
    __tablename__ = "tasks"
    id = Column(Integer, primary_key=True)
    name = Column(String, nullable=False, index=True)
    is_complete = Column(Boolean, default=False)