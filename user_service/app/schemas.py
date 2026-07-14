from pydantic import Field,BaseModel

class UserRequest(BaseModel):
    name: str = Field(..., min_length=1, max_length=10)
    phone_number:int = Field(..., ge= 1000000000, le=9999999999)

class UserRespond(BaseModel):
    id: int
    name: str
    phone_number: int