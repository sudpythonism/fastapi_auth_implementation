


from pydantic import BaseModel, EmailStr, Field
from db.config import Base



class UserBase(Base):
    email : EmailStr
    username : str = Field(max_length=50, min_length=3)
    full_name : str = Field(max_length=64, min_length=3)



class UserCreate(UserBase):
    password : str = Field(min_length=6, max_length=128)
    
    model_config = {
        "from_attributes": True
    }


class UserRead(UserBase):
    id : int
    is_active : bool

    model_config = {
        "from_attributes": True
    }

class UserUpdate(BaseModel):
    # email : EmailStr | None = None
    username : str | None = Field(default=None, max_length=50, min_length=3)
    full_name : str | None = Field(default=None, max_length=64, min_length=3)
    password : str | None = Field(default=None, min_length=6, max_length=128)
    # is_active : bool | None = None

