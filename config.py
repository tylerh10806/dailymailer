import os
from dotenv import load_dotenv

load_dotenv()

# Database
DB_HOST = os.getenv("DB_HOST", "localhost")
DB_PORT = os.getenv("DB_PORT", "5432")
DB_NAME = os.getenv("DB_NAME", "photomailer")
DB_USER = os.getenv("DB_USER", "photomailer")
DB_PASSWORD = os.getenv("DB_PASSWORD", "")

# Email
GMAIL_ADDRESS = os.getenv("GMAIL_ADDRESS", "")
GMAIL_APP_PASSWORD = os.getenv("GMAIL_APP_PASSWORD", "")
EMAIL_SUBJECT = os.getenv("EMAIL_SUBJECT", "Your Daily Photo")
EMAIL_FROM_NAME = os.getenv("EMAIL_FROM_NAME", "Daily Photo")

# Photos
PHOTOS_DIR = os.getenv("PHOTOS_DIR", "/mnt/photos")