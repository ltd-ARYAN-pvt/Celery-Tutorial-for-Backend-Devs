import smtplib
import os
from dotenv import load_dotenv
load_dotenv()

def send_email(subject, body, to_email):
    try:
        from_email = os.getenv("email")
        password = os.getenv("email_password")

        server = smtplib.SMTP("smtp.gmail.com", 587)
        server.starttls()
        server.login(from_email, password)

        message = f"Subject: {subject}\n\n{body}"
        server.sendmail(from_email, to_email, message)
        server.quit()
        print("Email sent successfully!")

    except Exception as e:
        print(f"Failed to send email: {e}")

if __name__ == "__main__":
    subject = "Or Bhai, Ye Test Email Hai"
    body = "Yeh email Celery task se bheja gaya hai! Aapko mil gaya hai!"
    to_email = "enter_a_email@gmail.com"
    send_email(subject, body, to_email)