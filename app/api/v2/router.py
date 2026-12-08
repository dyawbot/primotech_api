from fastapi import APIRouter


from app.api.v2.webudget.device import devices
from app.api.v2.webudget.users import user_router

budgetRouter= APIRouter()


budgetRouter.include_router(user_router, prefix="/users", tags=["we-budget-users"])
budgetRouter.include_router(user_router, prefix="/email", tags=["we-budget-email-verification"])
budgetRouter.include_router(devices.protected_route, prefix="/devices", tags=["we-budget-devices-protected"])
