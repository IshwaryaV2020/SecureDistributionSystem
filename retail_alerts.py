import sqlite3
from pathlib import Path
from time import time

db_path = Path(__file__).resolve().parent / "instance" / "retail.db"
failed_attempts = {}

def record_alert(alert_username, alert_type, alert_details):
    with sqlite3.connect(db_path) as retail_conn:
        retail_conn.execute("""
            INSERT INTO retail_security_alerts
            (alert_username, alert_type, alert_details)
            VALUES (?, ?, ?)
        """, (alert_username, alert_type, alert_details))


def view_alerts():
    with sqlite3.connect(db_path) as retail_conn:
        retail_conn.row_factory = sqlite3.Row
        return retail_conn.execute("""
            SELECT * FROM retail_security_alerts
            ORDER BY alert_id DESC
        """).fetchall()

def check_failed_login(username):
    current_time = time()

    if username not in failed_attempts:
        failed_attempts[username] = []

    failed_attempts[username] = [
        attempt for attempt in failed_attempts[username]
        if current_time - attempt < 300
    ]

    failed_attempts[username].append(current_time)

    if len(failed_attempts[username]) == 3:
        record_alert(
            username,
            "Repeated Failed Login",
            "Three failed login attempts within five minutes."
        )

def check_login_limit(username):
    current_time = time()

    recent_attempts = [
        attempt for attempt in failed_attempts.get(username, [])
        if current_time - attempt < 300
    ]

    return len(recent_attempts) >= 3