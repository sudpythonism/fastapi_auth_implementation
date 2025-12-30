from fastapi import FastAPI, HTTPException, status, Depends
from app.auth import router as auth_router
from db.config import SessionDep
# from app.auth import userDep
from app.auth import get_current_user
from typing import Annotated


app = FastAPI()


app.include_router(auth_router)

user_dep = Annotated[dict, Depends(get_current_user)]


@app.get('/', status_code=status.HTTP_200_OK)
async def authorised(user:user_dep, db:SessionDep):
    if user is None:
        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail="Authentication failed.")
    return {'user':user}
