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