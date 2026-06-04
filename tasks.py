from celery_app import celery
from send_email3 import send_email
import time

@celery.task
def send_email_task(
    to_email,
    username
):
    time.sleep(5)  #--> Simulate a delay
    send_email(
        to_email,
        username
    )

@celery.task
def send_sms():
    pass

@celery.task
def send_push_notification():
    pass

@celery.task
def generate_report():
    pass