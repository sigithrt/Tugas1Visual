from database import Database

db = Database()
users = db.fetch_query('SELECT username, password FROM users')
print('Users yang bisa login:')
for u in users:
    print(f'Username: {u[0]}, Password: {u[1]}')
db.close()
