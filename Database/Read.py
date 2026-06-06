from db import conn, cursor

cursor.execute("SELECT * FROM users")

for i in cursor.fetchall():
    print(i)