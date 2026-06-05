# Daily Photo Mailer

A self-hosted app that sends a random photo to a list of subscribers every day via email. Built to send daily photos to family members.

## Infrastructure

- **LXC:** CT 302 on pve-services (`10.0.0.231`)
- **Web UI:** `http://10.0.0.231:5000`
- **Photos storage:** `tank/Misc/photomailerphotos` on TrueNAS, mounted at `/mnt/photos` in the container
- **SMB share:** `\\10.0.0.101\photomailerphotos` for uploading photos from Windows
- **Database:** PostgreSQL running in Docker on the same LXC

## How it works

A cron job runs every day at 9am and triggers `scheduler.py` inside the app container. It picks a random unsent photo from the database, emails it to all active subscribers, and marks it as sent. When all photos have been sent, reset them via the web UI to start the cycle over.

## Web UI

Access the web UI at `http://10.0.0.231:5000`.

- **Dashboard** -- manual send button to trigger an email immediately
- **Subscribers** -- add and remove subscribers
- **Photos** -- upload photos in batches, scan for new photos, reset sent status, delete photos

## Adding photos

Two ways to add photos:

1. Upload directly through the web UI at `/photos`
2. Copy files to `\\10.0.0.101\photomailerphotos` over SMB, then click Scan for New Photos

Supported formats: JPG, JPEG, PNG, HEIC

## Adding subscribers

Go to `http://10.0.0.231:5000/subscribers`, enter a name and email, and click Add Subscriber. To remove someone click Remove -- this deactivates them rather than deleting their record. They can be re-added later with the same email.

## Deployment

The app runs as two Docker containers managed by Docker Compose:

- `photomailer-db` -- Postgres, runs continuously
- `photomailer-app` -- Flask web server, runs continuously on port 5000

### Rebuilding after code changes

```bash
cd ~/daily-photo-mailer
git pull origin main
docker compose up -d --build --force-recreate
```

### Cron job

The cron job runs as root on the LXC. To edit it:

```bash
crontab -e
```

Current schedule: `0 9 * * * docker exec photomailer-app python app/scheduler.py`

### Database access

To access the database directly:

```bash
docker exec -it photomailer-db psql -U photomailer -d photomailer
```

## Project structure

```
daily-photo-mailer/
├── app/
│   ├── __init__.py
│   ├── db.py          # all database functions
│   ├── mailer.py      # email sending logic
│   ├── routes.py      # Flask routes
│   ├── scheduler.py   # cron entry point
│   └── templates/     # HTML templates
├── config.py          # reads settings from .env
├── server.py          # Flask entry point
├── init_db.py         # run once to create tables
├── docker-compose.yml
├── Dockerfile
└── requirements.txt
```