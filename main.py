from fastapi import FastAPI
from tasks import send_email_task
app = FastAPI()

@app.get("/ping")
def ping():
    return {"message": "pong"}

@app.post("/send-email")
def send_email_api():

    send_email_task.delay(
        to_email="fluffyspy81268887@gmail.com",
        username="Finance Bhai"
    )

    return {
        "message": "Email queued"
    }