from fastapi import FastAPI
from tasks import send_email_task
app = FastAPI()

@app.get("/ping")
def ping():
    return {"message": "pong"}

@app.post("/send-email")
def send_email_api():

    send_email_task.delay(
        to_email="Enter an email to send",
        username="Funny Username ;-)"
    )

    return {
        "message": "Email queued Successfully!"
    }