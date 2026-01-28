from fastapi import FastAPI
from motor.motor_asyncio import AsyncIOMotorClient
from beanie import init_beanie
from contextlib import asynccontextmanager
import os
from dotenv import load_dotenv

# Import your modules
from models.user import User
from routes import auth,analytics

load_dotenv()


@asynccontextmanager
async def lifespan(app: FastAPI):
    # 1. Read the link from .env
    # Example: "mongodb://localhost:27017/my_super_app"
    client = AsyncIOMotorClient(os.getenv("MONGO_URI"))

    # 2. Grab the name after the slash ("my_super_app")
    database = client.get_database("Analyzer")

    # 3. Initialize Beanie with that database
    await init_beanie(database=database, document_models=[User])

    print(f"✅ Connected to database: {database.name}")
    yield


app = FastAPI(lifespan=lifespan)

# Register Routes
app.include_router(auth.router, prefix="/auth", tags=["Authentication"])
app.include_router(analytics.router, prefix="/analytics", tags=["Analytics"])



@app.get("/")
def home():
    return {"message": "Backend is running!"}