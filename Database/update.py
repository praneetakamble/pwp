from db import conn, cursor

sql = "UPDATE users SET name = %s WHERE id = %s"

cursor.execute(sql, ("Jiya", 10))
conn.commit()

print("Record updated successfully!")