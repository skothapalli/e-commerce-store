from pydantic import BaseModel

class UserSchema(BaseModel):
    id: str
    username: str
    email: str