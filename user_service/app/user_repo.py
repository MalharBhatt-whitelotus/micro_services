from sqlalchemy.orm import Session

from user_service.app.models import User
def create_user(name: str, phone_number: int, db: Session):
    user = User(name=name, phone_number=phone_number)
    db.add(user)
    db.commit()
    db.refresh(user)
    return user

def validate_user(name: str, db: Session):
    result = db.query(User).filter(User.name == name).first()
    return result

def get_user(name: str, db: Session):
    result= db.query(User).filter(User.name == name).first()
    return result

def check_user(name:str, phone_number: int, db: Session):
    user = db.query(User).filter(User.name == name).first()
    return True if user.phone_number == phone_number else False

def delete_user(name:str, db: Session):
    user = db.query(User).filter(User.name == name).first()
    db.delete(user)
    db.commit()
    return user