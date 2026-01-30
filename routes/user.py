from fastapi import APIRouter,status,HTTPException,Depends
from sqlalchemy.orm import Session
from sqlalchemy.exc import IntegrityError
from utils.database import get_db
from models.userModel import User
from pydantic import BaseModel
from typing import Optional


class userData(BaseModel):
    username: str
    email: str
    password: str
    
class update(BaseModel):
    username: Optional[str] = None
    email: Optional[str] = None
    password: Optional[str] = None
    

router = APIRouter()

@router.post("/users/add")
def create_user(user: userData ,db: Session = Depends(get_db)):
   try:
        new_user = User(
        username = user.username,
        email = user.email,
        password = user.password
        )
    
        db.add(new_user)
    
        db.commit()
    
        db.refresh(new_user)
    
        return new_user
    
   except IntegrityError as err:
       db.rollback()
       return err

     
@router.get("/users")
def get_users(db: Session = Depends(get_db)):
   try:
       users = db.query(User).all()
       return users
    
   except IntegrityError as err:
       return err


@router.get("/users/{id}")
def get_user_by_id(id,db:Session = Depends(get_db)):
    try:
        user = db.query(User).get(id)
        return user
        
    except IntegrityError as err:
       return err
    
@router.patch("/users/update/{id}")
def update_user_(id,data:update,db:Session = Depends(get_db)):
    try:
        user = db.query(User).filter(User.user_id == id).first()
        if not user:
            raise HTTPException(status_code=404,detail="User no found")
        update_data = data.dict(exclude_unset=True)
        for key,value in update_data.items():
            setattr(user,key,value)
        
        db.commit()
        db.refresh(user)
    
        return user
        
        
    except IntegrityError as err:
       db.rollback()
       return err
        