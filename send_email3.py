import smtplib
from email.mime.multipart import MIMEMultipart
from email.mime.text import MIMEText
from email.mime.image import MIMEImage
from dotenv import load_dotenv
import os
load_dotenv()

def send_email(to_email, username):
    try:
        sender = os.getenv("email")
        receiver = to_email
        app_password = os.getenv("email_password")
        receiver_name = username

        msg = MIMEMultipart("related")
        msg["Subject"] = "Meri jaan aapka Favorite Photo Hai mere pas! 📸"
        msg["From"] = sender
        msg["To"] = receiver

        #--> HTML with embedded image
        html = f"""
        <html>
        <body>
            <h2>Hello {receiver_name} 👋</h2>
            <p>Yeh hai tumhara favorite photo! 📸 Jo mere pass hai ; )</p>
            <img src="cid:myimage" style="width:300px;">
            <p>Sent with love by RR Bois</p>
        </body>
        </html>
        """

        msg.attach(MIMEText(html, "html"))

        #--> Attach image
        with open("img/image.jpeg", "rb") as img:
            mime_img = MIMEImage(img.read())
            mime_img.add_header("Content-ID", "<myimage>")
            msg.attach(mime_img)

        #--> Send
        with smtplib.SMTP("smtp.gmail.com", 587) as server:
            server.starttls()
            server.login(sender, app_password)
            server.sendmail(sender, receiver, msg.as_string())

        print(f"Email with image sent to {receiver_name}!")

    except Exception as e:
        print(f"Failed to send email: {e}")