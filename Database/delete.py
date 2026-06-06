from db import conn, cursor

id = int(input("Enter user id: "))

sql = "DELETE FROM users WHERE id = %s"

cursor.execute(sql, (id,))
print("Record deleted successfully!")

conn.commit()