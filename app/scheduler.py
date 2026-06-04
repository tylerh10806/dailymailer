import sys
import os

sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from app.mailer import send_daily_photo

if __name__ == "__main__":
    send_daily_photo()