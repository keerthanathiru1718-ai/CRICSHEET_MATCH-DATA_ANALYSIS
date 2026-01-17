import mysql.connector
from mysql.connector import Error
import sys

# Redirect stdout/stderr
sys.stdout = open('verify_log.txt', 'w')
sys.stderr = sys.stdout

def test_connection():
    try:
        print("Attempting to connect to database 'cricsheet'...")
        connection = mysql.connector.connect(
            user='root',
            password='123456',
            host='localhost',
            database='cricsheet'
        )
        if connection.is_connected():
            db_info = connection.get_server_info()
            print("Connected to MySQL Server version ", db_info)
            cursor = connection.cursor()
            cursor.execute("select database();")
            record = cursor.fetchone()
            print("You're connected to database: ", record)
            
            # Check for tables
            cursor.execute("SHOW TABLES;")
            tables = cursor.fetchall()
            print("\nTables in database:")
            for table in tables:
                print(table)
                
            cursor.close()
            connection.close()
            print("\nConnection closed. Test PASSED.")
            
    except Error as e:
        print("\nError while connecting to MySQL", e)
        print("Test FAILED.")

if __name__ == "__main__":
    test_connection()
