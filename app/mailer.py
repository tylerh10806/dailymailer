import smtplib
import os
import sys
from email.mime.multipart import MIMEMultipart
from email.mime.text import MIMEText
from email.mime.image import MIMEImage
from PIL import Image
import pillow_heif

sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import config
from app.db import get_unsent_photo, mark_photo_sent, get_active_subscribers

pillow_heif.register_heif_opener()

def convert_to_jpeg(filepath):
    img = Image.open(filepath)
    jpeg_path = filepath.rsplit(".", 1)[0] + "_converted.jpg"
    img.convert("RGB").save(jpeg_path, "JPEG")
    return jpeg_path

def send_daily_photo():
    photo = get_unsent_photo()
    if not photo:
        print("No unsent photos remaining.")
        return

    photo_id, filename, filepath = photo

    if filename.lower().endswith(".heic"):
        filepath = convert_to_jpeg(filepath)

    subscribers = get_active_subscribers()
    if not subscribers:
        print("No active subscribers.")
        return

    with open(filepath, "rb") as f:
        image_data = f.read()

    for subscriber in subscribers:
        sub_id, name, email = subscriber

        msg = MIMEMultipart("related")
        msg["Subject"] = config.EMAIL_SUBJECT
        msg["From"] = f"{config.EMAIL_FROM_NAME} <{config.GMAIL_ADDRESS}>"
        msg["To"] = email

        html = f"""
        <html>
            <body>
                <p>Hi {name},</p>
                <p>Here is your photo for today!</p>
                <img src="cid:dailyphoto">
            </body>
        </html>
        """
        msg.attach(MIMEText(html, "html"))

        image = MIMEImage(image_data)
        image.add_header("Content-ID", "<dailyphoto>")
        msg.attach(image)

        with smtplib.SMTP_SSL("smtp.gmail.com", 465) as server:
            server.login(config.GMAIL_ADDRESS, config.GMAIL_APP_PASSWORD)
            server.sendmail(config.GMAIL_ADDRESS, email, msg.as_string())
            print(f"Sent to {email}")

    mark_photo_sent(photo_id)
    print(f"Marked photo {photo_id} as sent.")