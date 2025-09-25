import os, csv, sqlite3

DB_DIR = os.path.join("db")
DB_PATH = os.path.join(DB_DIR, "professors.db")
CSV_PATH = os.path.join("data", "gsu_cs_professors.csv")
SCHEMA = "schema.sql"

def ensure_dirs():
    os.makedirs(DB_DIR, exist_ok=True)

def run_schema(conn):
    with open(SCHEMA, "r", encoding="utf-8") as f:
        conn.executescript(f.read())

def seed_gsu(conn):
    cur = conn.cursor()
    # 1) Institution (GSU)
    cur.execute("""
        INSERT OR IGNORE INTO institutions (institution_id, name, city, state, type)
        VALUES (1, 'Georgia State University', 'Atlanta', 'GA', 'public')
    """)
    # 2) Department (Computer Science)
    cur.execute("""
        INSERT OR IGNORE INTO departments (department_id, institution_id, name)
        VALUES (1, 1, 'Computer Science')
    """)
    conn.commit()

def load_professors_from_csv(conn):
    cur = conn.cursor()
    with open(CSV_PATH, newline="", encoding="utf-8") as f:
        reader = csv.DictReader(f)
        inserted, skipped = 0, 0
        for row in reader:
            name = (row.get("name") or "").strip()
            dept = (row.get("department") or "").strip()
            if not name:
                skipped += 1
                continue
            # We seeded department_id=1 for CS at GSU
            # If dept is not CS, skip in this update
            if dept.lower() != "computer science":
                skipped += 1
                continue
            try:
                cur.execute("""
                    INSERT OR IGNORE INTO professors (department_id, name)
                    VALUES (?, ?)
                """, (1, name))
                inserted += cur.rowcount  # 1 if inserted, 0 if duplicate
            except Exception as e:
                print("Error inserting:", name, e)
        conn.commit()
    return inserted, skipped

def main():
    ensure_dirs()
    conn = sqlite3.connect(DB_PATH)
    run_schema(conn)
    seed_gsu(conn)
    inserted, skipped = load_professors_from_csv(conn)
    conn.close()
    print(f"Done. Inserted: {inserted}, Skipped: {skipped}. DB -> {DB_PATH}")

if __name__ == "__main__":
    main()
