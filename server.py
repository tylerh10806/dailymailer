import sys
import os

sys.path.append(os.path.dirname(os.path.abspath(__file__)))

from flask import Flask
from app.routes import main

app = Flask(__name__, template_folder="app/templates")
app.register_blueprint(main)

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)