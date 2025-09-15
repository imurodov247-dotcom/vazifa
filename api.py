from fastapi import APIRouter,Depends,HTTPException,status
from sqlalchemy.orm import Session
from sqlalchemy.testing.suite.test_reflection import users

from models import get_db,Users
from schemas import UserResponse
from typing import List
from fastapi.security import HTTPBasic,HTTPBasicCredentials

router=APIRouter()
security=HTTPBasic()


admin_username="admin"
admin_parol="parol654"


def get_current_user(credentials:HTTPBasicCredentials=Depends(security)):
    if credentials.username !=admin_username or credentials.password !=admin_parol:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Admin emas ekansiz"
        )
    return credentials.username
@router.get("/hello",response_model=List[UserResponse])
def handle_hello(session:Session=Depends(get_db)):
    print("request methodga  keldi")
    userlar=session.query(Users).all()
    print("request method tugadi")
    return userlar

@router.post("/hello,",response_model=UserResponse)
def handle_hello(data:dict,session: Session = Depends(get_db),current_user:str= Depends(get_current_user)):
    user=Users(**data)
    session.add(user)
    session.commit(user)
    session.refresh(user)
    session.query(Users).all()
    return user


