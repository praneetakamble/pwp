from db import conn, cursor

sql = """INSERT INTO users (name, city, mobileno) VALUES (%s, %s, %s)"""

cursor.execute(sql, ("Nikhil", "Kolhapur", "1234567890"))

conn.commit()

print("Record inserted successfully!")

cursor.close()
conn.close()