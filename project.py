import sqlite3
import subprocess
import os



def contains_digit(input_string):
    for char in input_string:
        if char.isdigit():
            return True
    return False



# Function to initialize SQLite database and table
def init_db():
    conn = sqlite3.connect('data.db')
    c = conn.cursor()
    c.execute('CREATE TABLE IF NOT EXISTS users (id INTEGER PRIMARY KEY AUTOINCREMENT, name TEXT, age INTEGER, email TEXT)')
    conn.commit()
    conn.close()

# Function to create a new record (Create operation)
def create_record(name, age, email):
    conn = sqlite3.connect('data.db')
    c = conn.cursor()
    c.execute('INSERT INTO users (name, age, email) VALUES (?, ?, ?)', (name, age, email))
    conn.commit()
    conn.close()

# Function to read and display all records (Read operation)
def display_records():
    conn = sqlite3.connect('data.db')
    c = conn.cursor()
    c.execute('SELECT * FROM users')
    rows = c.fetchall()
    conn.close()

    for row in rows:
        print(row)

# Function to update a record (Update operation)
def update_record(user_id, name, age, email):
    conn = sqlite3.connect('data.db')
    c = conn.cursor()
    c.execute('UPDATE users SET name=?, age=?, email=? WHERE id=?', (name, age, email, user_id))
    conn.commit()
    conn.close()

# Function to delete a record (Delete operation)
def delete_record(user_id):
    conn = sqlite3.connect('data.db')
    c = conn.cursor()
    c.execute('DELETE FROM users WHERE id=?', (user_id,))
    conn.commit()
    conn.close()

# Main function to run the CLI interface
def main():
    init_db()

    while True:
        print("\n=== CRUD Application Menu ===")
        print("1. Create Record")
        print("2. Read Records")
        print("3. Update Record")
        print("4. Delete Record")
        print("5. Exit")

        choice = input("Enter your choice: ")

        if choice == '1':
            while True:
                name = input("Enter name: ")
                checking = contains_digit(name)
                if checking:
                    print("invalid name")
                else:
                    age = int(input("Enter age: "))
                    email = input("Enter email: ")
                    create_record(name, age, email)
                    print("Record created successfully.")
                    break
        elif choice == '2':
            print("\n=== Displaying Records ===")
            display_records()
        elif choice == '3':
            user_id = int(input("Enter user ID to update: "))
            name = input("Enter new name: ")
            age = int(input("Enter new age: "))
            email = input("Enter new email: ")
            update_record(user_id, name, age, email)
            print("Record updated successfully.")
        elif choice == '4':
            user_id = int(input("Enter user ID to delete: "))
            delete_record(user_id)
            print("Record deleted successfully.")
        elif choice == '5':
            print("Exiting...")
            break
        else:
            subprocess.run("cls" if os.name == "nt" else "clear", shell=True)
            print("Invalid choice. Please enter a valid option.")

if __name__ == "__main__":
    main()





 