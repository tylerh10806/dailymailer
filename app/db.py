import psycopg2
import sys
import os

sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import config

def get_connection():
    return psycopg2.connect(
        host=config.DB_HOST,
        port=config.DB_PORT,
        dbname=config.DB_NAME,
        user=config.DB_USER,
        password=config.DB_PASSWORD
    )

def get_unsent_photo():
    conn = get_connection()
    cur = conn.cursor()
    cur.execute("""
        SELECT id, filename, filepath
        FROM photos
        WHERE sent = false
        ORDER BY RANDOM()
        LIMIT 1
    """)
    row = cur.fetchone()
    cur.close()
    conn.close()
    return row

def mark_photo_sent(photo_id):
    conn = get_connection()
    cur = conn.cursor()
    cur.execute("""
        UPDATE photos
        SET sent = true, sent_date = NOW()
        WHERE id = %s
    """, (photo_id,))
    conn.commit()
    cur.close()
    conn.close()

def get_active_subscribers():
    conn = get_connection()
    cur = conn.cursor()
    cur.execute("""
        SELECT id, name, email
        FROM subscribers
        WHERE active = true
    """)
    rows = cur.fetchall()
    cur.close()
    conn.close()
    return rows

def get_all_photos():
    conn = get_connection()
    cur = conn.cursor()
    cur.execute("""
        SELECT id, filename, filepath, sent, sent_date
        FROM photos
        ORDER BY sent, id
    """)
    rows = cur.fetchall()
    cur.close()
    conn.close()
    return rows

def add_subscriber(name, email):
    conn = get_connection()
    cur = conn.cursor()
    cur.execute("""
        INSERT INTO subscribers (name, email, active)
        VALUES (%s, %s, true)
        ON CONFLICT (email) DO UPDATE SET active = true, name = EXCLUDED.name
    """, (name, email))
    conn.commit()
    cur.close()
    conn.close()

def deactivate_subscriber(subscriber_id):
    conn = get_connection()
    cur = conn.cursor()
    cur.execute("""
        UPDATE subscribers
        SET active = false
        WHERE id = %s
    """, (subscriber_id,))
    conn.commit()
    cur.close()
    conn.close()

def add_photo():
    import os
    conn = get_connection()
    cur = conn.cursor()
    
    # add new photos
    for filename in os.listdir(config.PHOTOS_DIR):
        if filename.lower().endswith((".jpg", ".jpeg", ".png", ".heic")):
            filepath = os.path.join(config.PHOTOS_DIR, filename)
            cur.execute("""
                INSERT INTO photos (filename, filepath)
                VALUES (%s, %s)
                ON CONFLICT (filename) DO NOTHING
            """, (filename, filepath))
    
    # remove records for photos no longer on disk
    cur.execute("SELECT id, filepath FROM photos")
    all_photos = cur.fetchall()
    for photo_id, filepath in all_photos:
        if not os.path.exists(filepath):
            cur.execute("DELETE FROM photos WHERE id = %s", (photo_id,))

    conn.commit()
    cur.close()
    conn.close()

def reset_photo(photo_id):
    conn = get_connection()
    cur = conn.cursor()
    cur.execute("""
        UPDATE photos
        SET sent = false, sent_date = NULL
        WHERE id = %s
    """, (photo_id,))
    conn.commit()
    cur.close()
    conn.close()

def delete_photo(photo_id):
    conn = get_connection()
    cur = conn.cursor()
    cur.execute("SELECT filepath FROM photos WHERE id = %s", (photo_id,))
    row = cur.fetchone()
    if row:
        filepath = row[0]
        if os.path.exists(filepath):
            os.remove(filepath)
        cur.execute("DELETE FROM photos WHERE id = %s", (photo_id,))
    conn.commit()
    cur.close()
    conn.close()