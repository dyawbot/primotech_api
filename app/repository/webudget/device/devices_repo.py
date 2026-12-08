from sqlalchemy.exc import IntegrityError
from sqlalchemy.ext.asyncio import AsyncSession
from app.model.we_budget.user_device_models import UserDeviceModels as Devices
from app.schemas.webudget.users.users_shema import UserDeviceRegistrationSchema
from app.model.helper import StatusHelper
from datetime import datetime

async def register_device(db: AsyncSession, device_info: UserDeviceRegistrationSchema):
    try:
        new_device = Devices(
            device_id=device_info.device_id,
            user_id=device_info.user_id,
            created_at=datetime.utcnow()
        )
        db.add(new_device)
        await db.commit()
        await db.refresh(new_device)
        return StatusHelper(code=200, status="Success", message="Device registered successfully", result=new_device)
    
    except IntegrityError as e:
        # await db.rollback()
        print(str(e))
        return StatusHelper(code=422, status="Error", message="User already has a registered device. Please remove the old one first.")
    except Exception as e:
        print(e)
        await db.rollback()
        return StatusHelper(code=500, status="Error", message=f"An error occurred: {str(e)}")