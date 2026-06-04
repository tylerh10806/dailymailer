import os
import config
from flask import Blueprint, render_template, request, redirect, url_for
from app.db import get_active_subscribers, get_all_photos, add_subscriber, deactivate_subscriber, add_photo, reset_photo
from app.mailer import send_daily_photo
from werkzeug.utils import secure_filename
from app.db import get_active_subscribers, get_all_photos, add_subscriber, deactivate_subscriber, add_photo, reset_photo, delete_photo

main = Blueprint("main", __name__)

@main.route("/")
def dashboard():
    return render_template("dashboard.html")

@main.route("/subscribers")
def subscribers():
    subs = get_active_subscribers()
    return render_template("subscribers.html", subscribers=subs)

@main.route("/subscribers/add", methods=["POST"])
def add_sub():
    name = request.form["name"]
    email = request.form["email"]
    add_subscriber(name, email)
    return redirect(url_for("main.subscribers"))

@main.route("/subscribers/deactivate/<int:id>")
def deactivate_sub(id):
    deactivate_subscriber(id)
    return redirect(url_for("main.subscribers"))

@main.route("/photos")
def photos():
    all_photos = get_all_photos()
    return render_template("photos.html", photos=all_photos)

@main.route("/photos/scan")
def scan_photos():
    add_photo()
    return redirect(url_for("main.photos"))

@main.route("/photos/reset/<int:id>")
def reset_photo_route(id):
    reset_photo(id)
    return redirect(url_for("main.photos"))

@main.route("/send", methods=["POST"])
def send():
    send_daily_photo()
    return redirect(url_for("main.dashboard"))

@main.route("/photos/upload", methods=["POST"])
def upload_photos():
    files = request.files.getlist("photos")
    for file in files:
        if file.filename == "":
            continue
        filename = secure_filename(file.filename)
        filepath = os.path.join(config.PHOTOS_DIR, filename)
        file.save(filepath)
    add_photo()
    return redirect(url_for("main.photos"))

@main.route("/photos/delete/<int:id>")
def delete_photo_route(id):
    delete_photo(id)
    return redirect(url_for("main.photos"))