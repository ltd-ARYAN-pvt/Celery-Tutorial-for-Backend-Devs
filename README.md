# 🚀 Celery Tutorial for Beginner Backend Devs
**Author:- Aryan Pandey**

A beginner-friendly project demonstrating how to use **Celery**, **Redis**, and **FastAPI** to execute background tasks without blocking API requests.

This repository is designed for backend developers who want to understand:

* What Celery is
* Why background tasks are important
* How Redis works with Celery
* How FastAPI communicates with Celery workers
* How to send emails asynchronously
* How retries and task queues work in production systems

---

# 📖 What Problem Does Celery Solve?

Suppose a user registers on your application.

After registration, you need to:

* Send a welcome email
* Send an OTP
* Generate a PDF report
* Notify another service

A naive implementation would execute everything inside the API request:

```python
@app.post("/register")
def register_user():
    create_user()
    send_email()
    generate_pdf()
    send_sms()

    return {"message": "User registered"}
```

The problem?

The user waits until all operations complete.

```text
User
  ↓
FastAPI
  ↓
Email (2 sec)
  ↓
PDF (3 sec)
  ↓
SMS (1 sec)
  ↓
Response
```

Total response time:

```text
6+ seconds
```

This creates a poor user experience.

---

# ✅ Solution: Celery

Celery allows us to move slow operations into background workers.

```text
User
  ↓
FastAPI
  ↓
Redis Queue
  ↓
Immediate Response

Celery Worker
  ↓
Email
  ↓
SMS
  ↓
PDF
```

Now the API responds almost instantly.

---

# 🏗️ Architecture

```text
                ┌─────────────┐
                │   Client    │
                └──────┬──────┘
                       │
                       ▼
                ┌─────────────┐
                │   FastAPI   │
                └──────┬──────┘
                       │
                       ▼
                ┌─────────────┐
                │    Redis    │
                │ (Broker)    │
                └──────┬──────┘
                       │
                       ▼
                ┌─────────────┐
                │   Celery    │
                │   Worker    │
                └──────┬──────┘
                       │
                       ▼
                Send Email
```

---

# 🧠 Understanding the Components

## FastAPI

Handles incoming HTTP requests.

Example:

```python
send_email_task.delay(...)
```

Instead of sending the email directly, FastAPI places a task into Redis.

---

## Redis

Redis acts as a message queue.

It temporarily stores tasks waiting to be executed.

Example:

```json
{
  "task": "send_email_task",
  "args": [
    "Welcome",
    "Hello User",
    "abc@gmail.com"
  ]
}
```

---

## Celery Worker

A Celery worker is a separate process that continuously listens for new tasks.

```text
Any task available?
Any task available?
Any task available?
```

When a task arrives:

```text
Task Received
↓
Execute Task
↓
Mark Success/Failure
```

---

# 📂 Project Structure

```text
project/
│
├── main.py
├── celery_app.py
├── tasks.py
├── email_service.py
├── .env
└── requirements.txt
```

---

# ⚙️ Celery Configuration

## celery_app.py

```python
from celery import Celery

celery = Celery(
    "tasks",
    broker="redis://localhost:6379/0",
    backend="redis://localhost:6379/0"
)
```

---

# 📧 Email Service

## email_service.py

```python
import smtplib
import os


def send_email(subject, body, to_email):

    from_email = os.getenv("email")
    password = os.getenv("email_password")

    server = smtplib.SMTP("smtp.gmail.com", 587)

    server.starttls()

    server.login(
        from_email,
        password
    )

    message = f"Subject: {subject}\n\n{body}"

    server.sendmail(
        from_email,
        to_email,
        message
    )

    server.quit()
```

---

# 📨 Creating Celery Tasks

## tasks.py

```python
from celery_app import celery
from email_service import send_email


@celery.task
def send_email_task(
    subject,
    body,
    to_email
):
    send_email(
        subject,
        body,
        to_email
    )
```

---

# 🚀 FastAPI Endpoint

## main.py

```python
from fastapi import FastAPI
from tasks import send_email_task

app = FastAPI()


@app.post("/send-email")
def send_email_api():

    send_email_task.delay(
        "Welcome",
        "Hello User",
        "abc@gmail.com"
    )

    return {
        "message": "Email queued"
    }
```

---

# 🔥 Why `.delay()` Is Important

Bad:

```python
send_email(...)
```

FastAPI waits until email is sent.

Good:

```python
send_email_task.delay(...)
```

Task is pushed to Redis and FastAPI responds immediately.

---

# 🐳 Running Redis with Docker

Pull and run Redis:

```bash
docker run -d \
--name redis-server \
-p 6379:6379 \
redis
```

Verify:

```bash
docker ps
```

---

# ▶️ Starting the Application

## 1. Start Redis

```bash
docker start redis-server
```

---

## 2. Start Celery Worker

Linux/macOS:

```bash
celery -A tasks worker --loglevel=info
```

Windows:

```bash
celery -A tasks worker --pool=solo --loglevel=info
```

---

## 3. Start FastAPI

```bash
uvicorn main:app --reload
```

---

# 🪟 Windows Users

Celery often has multiprocessing issues on Windows.

Common error:

```text
PermissionError: [WinError 5]
```

Solution:

```bash
celery -A tasks worker --pool=solo --loglevel=info
```

This is the recommended setup for learning and development on Windows.

---

# 🔄 Retries

One of Celery's strongest features is automatic retries.

Example:

```python
@celery.task(
    bind=True,
    max_retries=3
)
def send_email_task(
    self,
    subject,
    body,
    to_email
):

    try:
        send_email(
            subject,
            body,
            to_email
        )

    except Exception as e:
        raise self.retry(
            exc=e,
            countdown=60
        )
```

If email sending fails:

* Retry after 60 seconds
* Retry up to 3 times

---

# 📚 Multiple Tasks

A single Celery application can execute many tasks.

```python
@celery.task
def send_email_task():
    pass


@celery.task
def send_sms_task():
    pass


@celery.task
def generate_pdf_task():
    pass


@celery.task
def process_attendance_task():
    pass
```

---

# 🧠 Broker vs Backend

Many beginners confuse these concepts.

## Broker

Stores pending tasks.

Examples:

* Redis
* RabbitMQ
* Amazon SQS

```text
FastAPI
   ↓
 Broker
   ↓
 Worker
```

---

## Backend

Stores task results and status.

Examples:

* Redis
* PostgreSQL
* MySQL

```text
Task
 ↓
SUCCESS
 ↓
Result Stored
```

---

# Common Configurations

## Redis + Redis

```python
broker="redis://localhost:6379/0"
backend="redis://localhost:6379/0"
```

Most common for learning.

---

## RabbitMQ + Redis

```python
broker="amqp://guest@localhost//"
backend="redis://localhost:6379/0"
```

Very common in production.

---

## RabbitMQ + PostgreSQL

```python
broker="amqp://guest@localhost//"
backend="db+postgresql://..."
```

Useful when task results need long-term persistence.

---

# 🎯 Real Backend Use Cases

Celery is commonly used for:

* Email sending
* OTP delivery
* SMS notifications
* PDF generation
* Report generation
* Data processing
* Scheduled jobs
* Image processing
* Attendance calculation
* Salary computation
* WhatsApp notifications
* Retry mechanisms

---

# Mental Model

Think of the system like this:

```text
FastAPI = Receptionist

Redis = Waiting Room

Celery Worker = Employee

Backend = Status Board
```

When you call:

```python
send_email_task.delay(...)
```

you are effectively saying:

"Put this work into the waiting room. One of the employees will complete it later."

---

# Learning Outcomes

After completing this project you should understand:

✅ Celery fundamentals

✅ Background task processing

✅ Redis as a message broker

✅ Worker architecture

✅ FastAPI integration

✅ Docker basics

✅ Retry mechanisms

✅ Broker vs Backend

✅ Production-ready backend patterns

---

Happy Learning! 🚀

Background processing is one of the most important concepts in modern backend engineering, and Celery remains one of the most widely used solutions for it in Python ecosystems.