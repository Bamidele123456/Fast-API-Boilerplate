from beanie import Document
from pydantic import EmailStr
from datetime import datetime

class User(Document):
    email: EmailStr
    password_hash: str
    created_at: datetime = datetime.now()
    is_active: bool = True


    class Settings:
        name = "users"  # The collection name in MongoDB