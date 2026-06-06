from db import conn, cursor

def insert():
    name = input("Enter name: ")
    city = input("Enter city: ")
    mobileno = input("Enter mobile number: ")

    sql = """
    INSERT INTO users(name, city, mobileno) VALUES (%s, %s, %s);
    """
    cursor.execute(sql, (name, city, mobileno))
    conn.commit()

    print("New User Added Successfully")


def users():
    sql = "Select * from users"
    cursor.execute(sql)

    for row in cursor.fetchall():
        print(row)


def update():
    id = int(input("Enter user id: "))
    city = input("Enter new city: ")

    sql = "UPDATE users SET city = %s WHERE id = %s;"
    cursor.execute(sql, (city, id))
    conn.commit()

    print("User Updated Successfully")


def delete():
    id = int(input("Enter user id: "))
    sql = "DELETE FROM users WHERE id = %s;"
    cursor.execute(sql, (id,))
    conn.commit()

    print("User Deleted Successfully")


while True:
    print("1.Show Users")
    print("2.Add User")
    print("3. Update User")
    print("4. Delete User")
    print("5.Exit")

    choice = int(input("Enter your choice: "))

    if choice == 1:
        users()
        print("User Fetched Successfully")

    elif choice == 2:
        #print("Inserted Successfully")
        insert()

    elif choice == 3:
        update()

    elif choice == 4:
        delete()

    elif choice == 5:
        print("Exiting...")
        break
    
    else:
        print("Invalid Choice")
        break

