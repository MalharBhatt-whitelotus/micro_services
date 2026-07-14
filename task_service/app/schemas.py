from pydantic import Field, BaseModel

class TaskRequest(BaseModel):
    name: str = Field(..., min_length=1, max_length=100)
    is_complete: bool | None = False

class TaskResponse(BaseModel):
    id: int
    name: str
    is_complete: bool