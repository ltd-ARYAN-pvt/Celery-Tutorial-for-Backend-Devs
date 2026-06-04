import smtplib
import os
from email.mime.multipart import MIMEMultipart
from email.mime.text import MIMEText
from dotenv import load_dotenv
load_dotenv()

html_template = """
<html>
  <body style="font-family: Arial, sans-serif; background-color: #f4f4f4; padding: 20px;">
    <div style="max-width: 600px; margin: auto; background: white; padding: 20px; border-radius: 10px;">
      <h2 style="color: #4CAF50;">Hello 👋</h2>
      <p style="font-size: 16px; color: #333;">
        This is a <b>beautiful HTML email</b> sent using Python.
      </p>
      <a href="https://www.google.com" 
         style="display: inline-block; padding: 10px 20px; background: #4CAF50; color: white; text-decoration: none; border-radius: 5px;">
         Visit Website
      </a>
      <p style="margin-top: 20px; font-size: 12px; color: gray;">
        Sent using Python SMTP 💌
      </p>
    </div>
  </body>
</html>
"""

def send_email(subject, body, to_email):
    try:
        from_email = os.getenv("email")
        password = os.getenv("email_password")

        server = smtplib.SMTP("smtp.gmail.com", 587)
        server.starttls()
        server.login(from_email, password)

        msg = MIMEMultipart()
        msg['From'] = from_email
        msg['To'] = to_email
        msg['Subject'] = subject
        msg.attach(MIMEText(body, 'html'))

        server.sendmail(from_email, to_email, msg.as_string())
        server.quit()
        print("Email sent successfully!")

    except Exception as e:
        print(f"Failed to send email: {e}")