import mysql.connector

conn = mysql.connector.connect(
    host = "localhost",
    user = "root",
    password = "root",
    database = "crud"
)

cursor = conn.cursor()

if conn.is_connected():
    print("Database is connected")
else:
    print("Database is not connected")

