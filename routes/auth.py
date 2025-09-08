from fastapi import Depends, HTTPException
from models.user import User
from sqlalchemy.orm import Session
from pydantic_schema.user_create import UserCreate, UserLogin
from database import get_db
import uuid
import bcrypt
from fastapi import APIRouter

#Eviter de dupliquer l'appel de fastapi
Router = APIRouter() #Ensuite l'appelé dans le fichier main via app.include_router

@Router.post('/signup', status_code=201)
def SignUp_user(user: UserCreate, db: Session= Depends(get_db)):
    user_db = db.query(User).filter(User.email == user.email).first() #Recherche le premier utilisateur avec l'email obtenu 
    if user_db:
        raise HTTPException(400, 'User with the same Email exist')
    
    #ajouter des utilisateurs dans la db
    hashedPassword = bcrypt.hashpw(user.password.encode(), bcrypt.gensalt())
    user_db = User(id=str(uuid.uuid4()),name= user.name, email=user.email, password = hashedPassword)
    db.add(user_db)
    db.commit()
    db.refresh(user_db)
    return user_db

@Router.post('/login', status_code=201)
def Login_user(user: UserLogin, db: Session = Depends(get_db)):
    user_db = db.query(User).filter(User.email == user.email).first()
    if not user_db:
        raise HTTPException(400, "Email Doesn't Exist")
    compare_pw = bcrypt.checkpw(user.password.encode(), user_db.password)
    if not compare_pw:
        raise HTTPException(400, 'password not correct')
    return user_db