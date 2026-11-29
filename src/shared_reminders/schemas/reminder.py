from pydantic import BaseModel, Field
from datetime import date

# 
class ReminderBase(BaseModel):
    title: str
    description: str
    date_created: date

class ReminderCreate(ReminderBase):
    """Payload required when creating a new reminder."""
    pass 

class ReminderUpdate(BaseModel):
    # All fields optional for partial updates (PATCH)
    title: str | None = None
    description: str | None = None
    date_created: date | None = None

class ReminderResponse(ReminderBase):
    id: int

