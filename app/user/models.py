
from sqlalchemy import String
from sqlalchemy.orm import Mapped, mapped_column
from db.config import Base





class User(Base):
    __tablename__ = "Users"
    id : Mapped[int] = mapped_column(primary_key=True, autoincrement=True)
    # email : Mapped[str] = mapped_column(String(255), unique=True, nullable=False)
    username : Mapped[str] = mapped_column(String(50), unique=True, nullable=False)
    password : Mapped[str] = mapped_column(String(255), nullable=False)
    # full_name : Mapped[str] = mapped_column(String(100), nullable=False)
    is_active : Mapped[bool] = mapped_column(default=True)