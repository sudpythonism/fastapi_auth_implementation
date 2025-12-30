

from datetime import datetime, timedelta
from typing import Optional, Annotated
from fastapi import APIRouter, HTTPException, Depends
from pydantic import BaseModel, Field
from sqlalchemy.orm import Session
from sqlalchemy import select
from starlette import status
from passlib.context import CryptContext
from jose import JWTError, jwt
from fastapi.security import OAuth2PasswordBearer, OAuth2PasswordRequestForm
from app.user.models import User
from db.config import SessionDep


router = APIRouter(prefix="/auth", tags=["auth"])


# This is Token configuration not password
SECRET_KEY = "your_secret_key"
ALGORITHM = "HS256"
ACCESS_TOKEN_EXPIRE_MINUTES = 30


bcrypt_context = CryptContext(schemes=["bcrypt"], deprecated="auto")
oauth2_scheme = OAuth2PasswordBearer(tokenUrl="auth/token")


class CreateUserRequest(BaseModel):
    username: str = Field(max_length=32)
    password: str = Field(max_length=72)


class Token(BaseModel):
    access_token : str
    token_type : str



    
def create_access_token(username:str, user_id:int, expire_delta):
    encode = {"sub":username, "user_id":user_id}
    expires = datetime.now() + expire_delta
    encode.update({'exp':expires})
    return jwt.encode(encode, SECRET_KEY, algorithm=ALGORITHM)

async def authenticate_user(username:str, password:str, db:SessionDep) -> None | User:
    stmt = select(User).where(User.username == username)

    result = await db.execute(stmt)
    user = result.scalar_one_or_none()
    
    if not user:
        return None
    if not bcrypt_context.verify(password, user.password):
        return None
    return user



@router.post("/create", status_code=status.HTTP_201_CREATED)
async def create_user(db: SessionDep, 
                create_user_request:CreateUserRequest):
    
    stmt = select(User).where(User.username==create_user_request.username)

    result = await db.execute(stmt)
    user = result.scalar_one_or_none()

    if user:
        raise HTTPException(status_code=status.HTTP_409_CONFLICT, detail="Username already exist")

    create_user_model = User(
        username=create_user_request.username,
        password=bcrypt_context.hash(create_user_request.password)
    
    )
    db.add(create_user_model)
    await db.commit()





@router.post("/token", response_model=Token)
async def login_for_access_token(form_data:Annotated[OAuth2PasswordRequestForm, Depends()], db:SessionDep):
    user = await authenticate_user(form_data.username, form_data.password, db=db)
    if not user:
        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail="Could not validate user.")
    token = create_access_token(user.username, user.id, timedelta(minutes=20))

    return {"access_token":token, "token_type":"bearer"}








async def get_current_user(token:Annotated[str, Depends(oauth2_scheme)]):
    try:
        payload = jwt.decode(token=token, key=SECRET_KEY, algorithms=[ALGORITHM])
        username = payload.get("sub")
        user_id = payload.get("user_id")
        if username is None or user_id is None:
            raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail="Could not validate user.")
        return {"username":username, "user_id":user_id}
    except JWTError:
        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail="Could not validate user.")
        