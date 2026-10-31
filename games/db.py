import sqlite3
from datetime import datetime
from pathlib import Path

DB_PATH = Path(__file__).resolve().parent.parent / 'data' / 'games.db'


def get_connection():
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row
    return conn


def _parse_row(row):
    data = dict(row)
    if data.get('start_date') and isinstance(data['start_date'], str):
        try:
            data['start_date'] = datetime.strptime(
                data['start_date'][:19], '%Y-%m-%d %H:%M:%S'
            )
        except ValueError:
            pass
    return data


def execute_query(sql, params=None):
    conn = get_connection()
    try:
        cur = conn.cursor()
        cur.execute(sql, params or ())
        rows = cur.fetchall()
        return [_parse_row(row) for row in rows]
    finally:
        conn.close()


def execute_query_one(sql, params=None):
    rows = execute_query(sql, params)
    return rows[0] if rows else None

