from pydantic import BaseModel
from datetime import datetime

class Todo(BaseModel):
    title: str
    description: str
    is_completed: bool = False
    is_deleted: bool = False
    Creation: int = int(datetime.timestamp(datetime.now()))
    Updated_at: int = int(datetime.timestamp(datetime.now()))