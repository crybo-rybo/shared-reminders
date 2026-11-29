from fastapi import APIRouter, HTTPException, status
from shared_reminders.schemas.reminder import ReminderCreate, ReminderUpdate, ReminderResponse

router = APIRouter(prefix="/reminders", tags=["reminders"])

# Temporary in-memory database
fake_db: dict[int, dict] = {}
next_id = 1

# CREATE
@router.post("/", response_model=ReminderResponse, status_code=status.HTTP_201_CREATED)
def create_reminder(reminder: ReminderCreate):
    global next_id
    new_reminder = {"id": next_id, **reminder.model_dump()}
    fake_db[next_id] = new_reminder
    next_id += 1
    return new_reminder

# READ (All)
@router.get("/", response_model=list[ReminderResponse])
def read_reminders(skip: int = 0, limit: int = 10):
    reminders = list(fake_db.values())
    return reminders[skip : skip + limit]

# READ (One)
@router.get("/{reminder_id}", response_model=ReminderResponse)
def read_reminder(reminder_id: int):
    if reminder_id not in fake_db:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND, detail="Item not found"
        )
    return fake_db[reminder_id]

# UPDATE (Partial)
@router.patch("/{reminder_id}", response_model=ReminderResponse)
def update_reminder(reminder_id: int, reminder_update: ReminderUpdate):
    if reminder_id not in fake_db:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND, detail="Item not found"
        )

    stored_reminder = fake_db[reminder_id]
    # exclude_unset=True ignores fields the client didn't include in the JSON body
    update_data = reminder_update.model_dump(exclude_unset=True)
    stored_reminder.update(update_data)
    return stored_reminder

# DELETE
@router.delete("/{reminder_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_reminder(reminder_id: int):
    if reminder_id not in fake_db:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND, detail="Item not found"
        )
    del fake_db[reminder_id]