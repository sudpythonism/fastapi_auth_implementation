from app.user.schemas import UserCreate, UserUpdate
from app.user.models import User
from sqlalchemy.ext.asyncio import AsyncSession




async def create_user(db_session, user_create: UserCreate) -> User:
    new_user = User(
        email=user_create.email,
        username=user_create.username,
        password=user_create.password,
        full_name=user_create.full_name,
    )
    db_session.add(new_user)
    await db_session.commit()
    await db_session.refresh(new_user)
    return new_user

async def update_user(db_session, user: User, user_update: UserUpdate) -> User:
    if user_update.username is not None:
        user.username = user_update.username
    if user_update.full_name is not None:
        user.full_name = user_update.full_name
    if user_update.password is not None:
        user.password = user_update.password
    await db_session.commit()
    await db_session.refresh(user)
    return user

async def disable_user(db_session:AsyncSession, user:User) -> User:
    pass

async def delete_user(db_session:AsyncSession, user:User) -> User:
    await db_session.delete(user)
    await db_session.commit()
    await db_session.refresh(user)
    return user
    