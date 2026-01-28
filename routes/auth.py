from fastapi import APIRouter, HTTPException, Depends
from pydantic import BaseModel, EmailStr
from models.user import User
from functions.security import hash_password, verify_password, create_access_token

router = APIRouter()


# Pydantic Schemas for Request Body
class UserAuth(BaseModel):
    email: EmailStr
    password: str


@router.post("/signup")
async def signup(user_data: UserAuth):
    # Check if user exists
    existing_user = await User.find_one(User.email == user_data.email)
    if existing_user:
        raise HTTPException(status_code=400, detail="Email already registered")

    # Create new user
    hashed_pw = hash_password(user_data.password)
    new_user = User(email=user_data.email, password_hash=hashed_pw)
    await new_user.insert()
    access_token = create_access_token(data={"sub": str(new_user.id)})

    # ✅ CORRECT SYNTAX:
    return {
        "message": "User created successfully",
        "id": str(new_user.id),
        "access_token": access_token
    }


@router.post("/login")
async def login(user_data: UserAuth):
    user = await User.find_one(User.email == user_data.email)
    if not user or not verify_password(user_data.password, user.password_hash):
        raise HTTPException(status_code=400, detail="Invalid credentials")

    # Generate Token
    access_token = create_access_token(data={"sub": str(user.id)})

    return {"access_token": access_token, "token_type": "bearer"}
