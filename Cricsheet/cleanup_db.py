import mysql.connector as db

def cleanup():
    conn = db.connect(user='root', password='123456', host='localhost', database='cricsheet')
    cursor = conn.cursor()
    cursor.execute("SHOW TABLES")
    tables = [row[0] for row in cursor.fetchall()]
    for table in tables:
        print(f"Truncating {table}...")
        cursor.execute(f"TRUNCATE TABLE `{table}`")
    conn.commit()
    cursor.close()
    conn.close()
    print("Cleanup done.")

if __name__ == "__main__":
    cleanup()
