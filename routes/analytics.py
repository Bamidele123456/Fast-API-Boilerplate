from fastapi import APIRouter, Depends
from models.user import User
from decorators.require_auth import get_current_user  # Import your checker

router = APIRouter()


# 👇 OPTION 1: Protect a single route
@router.get("/dashboard-data")
async def get_dashboard_data(
        current_user: User = Depends(get_current_user)  # <--- THIS PROTECTS IT
):

    return {
        "message": f"Welcome back, {current_user.email}",
        "user_id": str(current_user.id),
        "secret_data": [10, 20, 30, 40]
    }

# 👇 OPTION 2: Protect this whole file (All routes below)
# router = APIRouter(dependencies=[Depends(get_current_user)])