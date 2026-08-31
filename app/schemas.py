from pydantic import BaseModel

class UserCreate(BaseModel):
    email: str
    password: str
    
class ProfileCreate(BaseModel):
    name: str
    headline: str
    bio: str