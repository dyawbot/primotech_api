from typing import Optional
from pydantic import BaseModel, model_validator


class LoginRequest(BaseModel):
    username: str
    password: Optional[str] =None
    token: Optional[str] = None

    @model_validator(mode='before')
    def check_username_or_token(cls, values):
        username, token = values.get('username'), values.get('token')
        if not username and not token:
            raise ValueError('Either username or you were logged in before.')
        return values