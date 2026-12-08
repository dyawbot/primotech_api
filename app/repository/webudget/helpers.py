from datetime import datetime, timedelta
from jose import JWTError, jwt
from typing import Optional
from fastapi import status
from nanoid import generate


from app.core.config import settings
from app.model.helper import StatusHelper
from app.schemas.webudget.users.users_shema import UserRegistrationShema

def create_access_token(data: dict, expires_delta: Optional[timedelta] = None):
    to_encode = data.copy()
    expire = datetime.now() + (expires_delta or timedelta(minutes=settings.access_token_expire_minutes()))
    expire = expire.timestamp()
    to_encode.update({"exp": expire})
    encoded_jwt = jwt.encode(to_encode,  settings.secret_key(), algorithm=settings.algorithm())
    return encoded_jwt


def verify_token(token: str):
    try:
        payload = jwt.decode(token, settings.secret_key(), algorithms=[settings.algorithm()])
        username: str = payload.get("email")
        subject : str = payload.get("sub")
        if username is None:
            return StatusHelper(code=status.HTTP_401_UNAUTHORIZED, status= "Error", message= "Invalid token")
        return str(username)
    except JWTError as e:
        print(str(e))
        return StatusHelper(code=status.HTTP_401_UNAUTHORIZED, status= "Error", message= str(e))


def generate_user_id() -> str:
    safe_alphabet = "23456789abcdefghijkmnopqrstuvwxyzABCDEFGHJKLMNPQRSTUVWXYZ"

    user_id = generate(alphabet=safe_alphabet, size=12)
    return user_id


def create_jwt(sub: str, user: UserRegistrationShema, type: str = "webudget_user"):
    jwt_data = {
        "sub": sub,
        "name": user.name,
        "email": user.email,
        "create_at": datetime.now().timestamp(),
        "role_type": "user",
        "type": type
    }
    access_token_expires = timedelta(minutes=settings.access_token_expire_minutes())
    access_token = create_access_token(data=jwt_data, expires_delta=access_token_expires)
    return access_token, access_token_expires