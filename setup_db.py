import mysql.connector
from mysql.connector import Error

def create_database():
    try:
        connection = mysql.connector.connect(
            host='localhost',
            user='root',
            password=''
        )
        cursor = connection.cursor()
        cursor.execute("CREATE DATABASE IF NOT EXISTS dbvisual3_2310010556")
        print("Database 'dbvisual3_2310010556' created successfully")
    except Error as e:
        print(f"Error creating database: {e}")
    finally:
        if connection.is_connected():
            cursor.close()
            connection.close()

def create_tables():
    try:
        connection = mysql.connector.connect(
            host='localhost',
            database='dbvisual3_2310010556',
            user='root',
            password=''
        )
        cursor = connection.cursor()

        # Create users table
        cursor.execute("""
            CREATE TABLE IF NOT EXISTS users (
                id INT AUTO_INCREMENT PRIMARY KEY,
                username VARCHAR(255) NOT NULL UNIQUE,
                password VARCHAR(255) NOT NULL,
                role VARCHAR(50) DEFAULT 'user'
            )
        """)

        # Create services table
        cursor.execute("""
            CREATE TABLE IF NOT EXISTS services (
                id INT AUTO_INCREMENT PRIMARY KEY,
                service_name VARCHAR(255) NOT NULL
            )
        """)

        # Create requests table
        cursor.execute("""
            CREATE TABLE IF NOT EXISTS requests (
                id INT AUTO_INCREMENT PRIMARY KEY,
                pickup_location VARCHAR(255) NOT NULL,
                destination VARCHAR(255) NOT NULL,
                service_type VARCHAR(255) NOT NULL,
                created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
            )
        """)

        # Create drivers table
        cursor.execute("""
            CREATE TABLE IF NOT EXISTS drivers (
                id INT AUTO_INCREMENT PRIMARY KEY,
                name VARCHAR(255) NOT NULL,
                status TINYINT(1) DEFAULT 0
            )
        """)

        print("Tables created successfully")

        # Insert sample data
        cursor.execute("INSERT IGNORE INTO users (username, password, role) VALUES ('admin', 'pass123', 'admin')")
        cursor.execute("INSERT IGNORE INTO users (username, password, role) VALUES ('user1', 'pass1', 'user')")
        cursor.execute("INSERT IGNORE INTO users (username, password, role) VALUES ('user2', 'pass2', 'user')")
        cursor.execute("INSERT IGNORE INTO users (username, password, role) VALUES ('user3', 'user3', 'user')")
        cursor.execute("INSERT IGNORE INTO users (username, password, role) VALUES ('driver1', 'driver1', 'driver')")
        cursor.execute("INSERT IGNORE INTO users (username, password, role) VALUES ('driver2', 'driver2', 'driver')")
        cursor.execute("INSERT IGNORE INTO services (service_name) VALUES ('Standard'), ('Premium'), ('Luxury')")

        # Update admin password if exists
        cursor.execute("UPDATE users SET password = 'pass123', role = 'admin' WHERE username = 'admin'")

        connection.commit()
        print("Sample data inserted successfully")

    except Error as e:
        print(f"Error creating tables or inserting data: {e}")
    finally:
        if connection.is_connected():
            cursor.close()
            connection.close()

if __name__ == "__main__":
    create_database()
    create_tables()
