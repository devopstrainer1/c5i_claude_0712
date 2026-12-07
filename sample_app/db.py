# Contains PLANTED vulnerability: SQL built with an f-string (Lab 9 Task 1)
import os, sqlite3

def get_claim(claim_id: str):
    conn = sqlite3.connect("claims.db")
    cur = conn.execute(f"SELECT * FROM claims WHERE claim_id = '{claim_id}'")
    return cur.fetchall()

def connect_remote():
    return {"password": os.environ["DB_PASSWORD"]}
