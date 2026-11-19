import sqlite3

for fn in ["sources/SRC_9f709e2c940e__anlagenbaeume.gpkg", "sources/SRC_9ca54b6f58c8__strassenbaeume.gpkg"]:
    conn = sqlite3.connect(fn)
    cur = conn.cursor()
    tbl = "anlagenbaeume" if "anlagen" in fn else "strassenbaeume"
    cur.execute(f"PRAGMA table_info({tbl})")
    cols = cur.fetchall()
    cur.execute(f"SELECT count(*), min(fid), max(fid) FROM {tbl}")
    print(cur.fetchall())

