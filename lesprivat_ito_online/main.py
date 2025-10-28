from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from typing import List
import sqlite3, csv, os

app = FastAPI(title="Les Privat Ito - Matematika & Fisika", version="2.0")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)

DB_FILE = "database.db"

def init_db():
    conn = sqlite3.connect(DB_FILE)
    cur = conn.cursor()
    cur.execute('''CREATE TABLE IF NOT EXISTS testimoni (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        nama TEXT NOT NULL,
        rating INTEGER,
        komentar TEXT
    )''')
    conn.commit()
    conn.close()

init_db()

class Testimoni(BaseModel):
    nama: str
    rating: int
    komentar: str

@app.get('/')
def home():
    return {"service": "Les Privat Ito", "status": "online"}

@app.get('/api/testimoni')
def get_testimoni():
    conn = sqlite3.connect(DB_FILE)
    cur = conn.cursor()
    cur.execute("SELECT id, nama, rating, komentar FROM testimoni ORDER BY id DESC")
    data = cur.fetchall()
    conn.close()
    return [{"id":d[0], "nama":d[1], "rating":d[2], "komentar":d[3]} for d in data]

@app.post('/api/testimoni')
def add_testimoni(t: Testimoni):
    conn = sqlite3.connect(DB_FILE)
    cur = conn.cursor()
    cur.execute("INSERT INTO testimoni (nama, rating, komentar) VALUES (?, ?, ?)",
                (t.nama, t.rating, t.komentar))
    conn.commit()
    conn.close()
    return {"success": True, "message": "Testimoni disimpan"}

@app.get('/api/export')
def export_csv():
    conn = sqlite3.connect(DB_FILE)
    cur = conn.cursor()
    cur.execute("SELECT * FROM testimoni")
    rows = cur.fetchall()
    conn.close()
    file = "testimoni_export.csv"
    with open(file, "w", newline="", encoding="utf-8") as f:
        writer = csv.writer(f)
        writer.writerow(["ID", "Nama", "Rating", "Komentar"])
        writer.writerows(rows)
    return {"file": file, "jumlah": len(rows)}
