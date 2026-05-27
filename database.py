import sqlite3
from security import encrypt_data, decrypt_data
# Users DB
USER_DB = "users.db"
def init_users():

    conn = sqlite3.connect(USER_DB)
    cursor = conn.cursor()

    cursor.execute("""
    CREATE TABLE IF NOT EXISTS users (
        username TEXT PRIMARY KEY,
        password BLOB
    )
    """)

    conn.commit()
    conn.close()
# Health DB
HEALTH_DB = "health.db"


def init_health():

    conn = sqlite3.connect(HEALTH_DB)
    cursor = conn.cursor()

    cursor.execute("""
    CREATE TABLE IF NOT EXISTS health (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        username TEXT,
        date TEXT,
        systolic TEXT,
        diastolic TEXT,
        sugar TEXT,
        weight TEXT,
        height TEXT
    )
    """)
    conn.commit()
    conn.close()
# 新增健康資料
def add_health_data(
        username,
        key,
        date,
        systolic,
        diastolic,
        sugar,
        weight,
        height
):

    conn = sqlite3.connect(HEALTH_DB)
    cursor = conn.cursor()

    cursor.execute("""
    INSERT INTO health
    (
        username,
        date,
        systolic,
        diastolic,
        sugar,
        weight,
        height
    )
    VALUES (?, ?, ?, ?, ?, ?, ?)
    """, (
        username,
        date,
        encrypt_data(systolic, key),
        encrypt_data(diastolic, key),
        encrypt_data(sugar, key),
        encrypt_data(weight, key),
        encrypt_data(height, key)
    ))

    conn.commit()
    conn.close()
# 查詢資料
def get_health_data(username, key):

    conn = sqlite3.connect(HEALTH_DB)
    cursor = conn.cursor()

    cursor.execute("""
    SELECT date,
           systolic,
           diastolic,
           sugar,
           weight,
           height
    FROM health
    WHERE username=?
    """, (username,))

    rows = cursor.fetchall()

    conn.close()

    result = []

    for r in rows:

        result.append({
            "日期": r[0],
            "收縮壓": decrypt_data(r[1], key),
            "舒張壓": decrypt_data(r[2], key),
            "血糖": decrypt_data(r[3], key),
            "體重": decrypt_data(r[4], key),
            "身高": decrypt_data(r[5], key)
        })

    return result