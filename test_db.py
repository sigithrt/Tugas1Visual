from database import Database

db = Database()
if db.connection:
    query = "SELECT * FROM users WHERE username = %s AND password = %s"
    result = db.fetch_query(query, ('admin', 'password'))
    if result:
        print("Login test successful: User found")
        print(result)
    else:
        print("Login test failed: User not found")
        # Check if table exists
        result_all = db.fetch_query("SELECT * FROM users")
        if result_all:
            print("Users in table:", result_all)
        else:
            print("No users in table")
    db.close()
else:
    print("Database connection failed")
