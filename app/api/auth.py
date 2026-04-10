from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from app.database import get_db
from app.models.user import User
from app.schemas.user import UserCreate, UserOut
from app.core.security import hash_password

router = APIRouter(prefix="/auth", tags=["auth"])

@router.post("/signup", response_model=UserOut, status_code=status.HTTP_201_CREATED)
def signup(user_data: UserCreate, db: Session = Depends(get_db)):
     existing_user = db.query(User).filter(User.email == user_data.email).first()
     if existing_user:
          raise HTTPException(
               status_code=400,
               detail="User with this email already exists"
          )
     
     new_user = User(
          email = user_data.email,
          full_name = user_data.full_name,
          hashed_password = hash_password(user_data.password)
     )

     db.add(new_user)
     db.commit()
     db.refresh(new_user)

     return new_user