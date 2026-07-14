from sqlalchemy import Column, Integer, String
from user_service.app.database import Base
class User(Base):
    __tablename__ = "users"
    id = Column(Integer, primary_key=True)
    name = Column(String, nullable=False, index=True)
    phone_number = Column(Integer, nullable=False, index=True)