from pydantic import Field, BaseModel

class TaskRequest(BaseModel):
    task_name: str = Field(..., min_length=1, max_length=100)
    user_name: str = Field(..., min_length=1, max_length=100)
    is_complete: bool | None = False

class TaskResponse(BaseModel):
    id: int
    task_name: str
    user_name: str
    is_complete: bool