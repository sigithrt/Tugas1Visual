import mysql.connector
from mysql.connector import Error

def alter_table():
    try:
        connection = mysql.connector.connect(
            host='localhost',
            database='dbvisual3_2310010556',
            user='root',
            password=''
        )
        cursor = connection.cursor()
        cursor.execute("ALTER TABLE users ADD COLUMN role VARCHAR(50) DEFAULT 'user'")
        connection.commit()
        print("Column 'role' added successfully")
    except Error as e:
        print(f"Error altering table: {e}")
    finally:
        if connection.is_connected():
            cursor.close()
            connection.close()

if __name__ == "__main__":
    alter_table()
