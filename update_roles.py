import mysql.connector
from mysql.connector import Error

def update_roles():
    try:
        connection = mysql.connector.connect(
            host='localhost',
            database='dbvisual3_2310010556',
            user='root',
            password=''
        )
        cursor = connection.cursor()
        cursor.execute("UPDATE users SET role = 'driver' WHERE username IN ('driver1', 'driver2')")
        connection.commit()
        print("Roles updated successfully")
    except Error as e:
        print(f"Error updating roles: {e}")
    finally:
        if connection.is_connected():
            cursor.close()
            connection.close()

if __name__ == "__main__":
    update_roles()
