from fastapi import APIRouter, Depends, Request, HTTPException

from sqlalchemy.ext.asyncio import AsyncSession
from app.db.dependencies import get_webudget_db
from app.api.authentications import authenticate_user as auth
from app.repository.webudget.device import devices_repo
from app.schemas.UserSchemas.users import Response
from app.schemas.webudget.users.users_shema import UserDeviceRegistrationSchema

protected_route  = APIRouter(dependencies=[Depends(auth)])



@protected_route.post('/register')
async def get_devices(request:  Request, request_schema: UserDeviceRegistrationSchema, db: AsyncSession=Depends(get_webudget_db)):
    user_data = request.state.user
    # print(user_data)

    request_schema.user_id = user_data.get("user_id")

    response = await devices_repo.register_device(db, request_schema)
    if response.code != 200:
        raise HTTPException(status_code=response.code, detail=response.message)
    else:
        # return response.result
        return Response(code=response.code, status=response.status, message=response.message, result=response.result).dict(exclude_none=True)
        # return {"message": f"Get Devices, {request_schema.dict()}"}   