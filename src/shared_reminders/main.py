import uvicorn
from fastapi import FastAPI
from shared_reminders.routers import health, reminders

app = FastAPI(title="Shared Reminders", version="0.1.0")

# Register route modules
app.include_router(health.router)
app.include_router(reminders.router)

@app.get("/")
def read_root():
    return{"message": "Server is running"}

def start():
    """Entry point for 'uv run shared-reminders."""
    uvicorn.run("shared_reminders.main:app", host="127.0.0.1", port=8000, reload=True)

if __name__ == "__main__":
    start()