import sqlite3
from pathlib import Path
from landmark_data import LANDMARKS
DB_PATH = Path(__file__).parent / "database" / "landmarks.db"
def get_connection():
    DB_PATH.parent.mkdir(parents=True, exist_ok=True)
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row
    return conn
def init_db():
    conn = get_connection()
    conn.execute("""CREATE TABLE IF NOT EXISTS landmarks (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        name TEXT NOT NULL UNIQUE, city TEXT, state TEXT, country TEXT NOT NULL,
        latitude REAL NOT NULL, longitude REAL NOT NULL, category TEXT,
        history TEXT, culture TEXT, facts TEXT, reference_prompt TEXT,
        image_query TEXT, wheelchair_access TEXT,
        created_at TEXT DEFAULT CURRENT_TIMESTAMP)""")
    existing = {r["name"] for r in conn.execute("SELECT name FROM landmarks")}
    for x in LANDMARKS:
        if x["name"] in existing: continue
        conn.execute("""INSERT INTO landmarks
        (name,city,state,country,latitude,longitude,category,history,culture,facts,reference_prompt,image_query,wheelchair_access)
        VALUES (?,?,?,?,?,?,?,?,?,?,?,?,?)""",
        (x["name"],x["city"],x["state"],x["country"],x["latitude"],x["longitude"],x["category"],
         x["history"],x["culture"],x["facts"],x["reference_prompt"],x["image_query"],
         x.get("wheelchair_access","Accessibility details vary; check the official site before visiting.")))
    conn.commit(); conn.close()
def all_landmarks():
    conn=get_connection(); rows=conn.execute("SELECT * FROM landmarks ORDER BY name").fetchall(); conn.close()
    return [dict(r) for r in rows]
def search_landmarks(query="", category="All"):
    conn=get_connection(); sql="SELECT * FROM landmarks WHERE 1=1"; params=[]
    if query:
        sql+=" AND (name LIKE ? OR country LIKE ? OR city LIKE ? OR category LIKE ?)"
        q=f"%{query}%"; params += [q,q,q,q]
    if category!="All": sql+=" AND category=?"; params.append(category)
    sql+=" ORDER BY name"; rows=conn.execute(sql,params).fetchall(); conn.close()
    return [dict(r) for r in rows]
def get_landmark(name):
    conn=get_connection(); row=conn.execute("SELECT * FROM landmarks WHERE name=?",(name,)).fetchone(); conn.close()
    return dict(row) if row else None
