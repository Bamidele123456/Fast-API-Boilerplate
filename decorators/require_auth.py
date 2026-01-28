# decorators/require_auth.py
from fastapi import Depends, HTTPException, status
from fastapi.security import OAuth2PasswordBearer
from jose import JWTError, jwt
from beanie import PydanticObjectId  # <--- Start using this
from functions.security import SECRET_KEY, ALGORITHM
from models.user import User

oauth2_scheme = OAuth2PasswordBearer(tokenUrl="/auth/login")


async def get_current_user(token: str = Depends(oauth2_scheme)):
    credentials_exception = HTTPException(
        status_code=status.HTTP_401_UNAUTHORIZED,
        detail="Could not validate credentials",
        headers={"WWW-Authenticate": "Bearer"},
    )
    try:
        payload = jwt.decode(token, SECRET_KEY, algorithms=[ALGORITHM])
        user_id: str = payload.get("sub")  # This is now the ID string
        if user_id is None:
            raise credentials_exception
    except JWTError:
        raise credentials_exception

    # Convert string back to MongoDB ObjectId
    try:
        oid = PydanticObjectId(user_id)
    except:
        raise credentials_exception

    # Find by ID (User.get is faster than find_one)
    user = await User.get(oid)

    if user is None:
        raise credentials_exception

    return user