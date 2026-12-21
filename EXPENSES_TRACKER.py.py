
import mysql.connector
import datetime

# Connect to MySQL
mydb = mysql.connector.connect(
    host="localhost",
    user="root",
    password="Sanju@221",
    database="expense_tracker"
)

mycursor = mydb.cursor()


# 1. Add Expense
def add_expense():
    category = input("Enter category: ")
    amount = float(input("Enter amount: "))
    description = input("Enter description: ")

    expense_date = datetime.date.today()

    sql = """INSERT INTO expenses
    (category, amount, description, expense_date)
    VALUES (%s, %s, %s, %s)"""

    values = (category, amount, description, expense_date)

    mycursor.execute(sql, values)
    mydb.commit()

    print("Expense added successfully!")


# 2. View Expenses
def view_expenses():
    mycursor.execute("SELECT * FROM expenses")
    result = mycursor.fetchall()

    for row in result:
        print(row)


# 3. Total Expenses
def total_expenses():
    mycursor.execute("SELECT SUM(amount) FROM expenses")
    result = mycursor.fetchone()

    print("Total Expenses:", result[0] or 0)


# 4. Search by Category
def search_expense():
    category = input("Enter category: ")

    sql = "SELECT * FROM expenses WHERE category = %s"
    mycursor.execute(sql, (category,))

    result = mycursor.fetchall()

    for row in result:
        print(row)


# 5. Delete Expense
def delete_expense():
    expense_id = int(input("Enter expense ID: "))

    sql = "DELETE FROM expenses WHERE expense_id = %s"
    mycursor.execute(sql, (expense_id,))
    mydb.commit()

    if mycursor.rowcount > 0:
        print("Expense deleted successfully!")
    else:
        print("Expense ID not found.")


# 6. Main Menu
while True:
    print("\n===== EXPENSE TRACKER =====")
    print("1. Add Expense")
    print("2. View Expenses")
    print("3. Total Expenses")
    print("4. Search by Category")
    print("5. Delete Expense")
    print("6. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        add_expense()

    elif choice == "2":
        view_expenses()

    elif choice == "3":
        total_expenses()

    elif choice == "4":
        search_expense()

    elif choice == "5":
        delete_expense()

    elif choice == "6":
        print("Thank you for using Expense Tracker!")
        break

    else:
        print("Invalid choice. Please try again.")


# Close database connection
mycursor.close()
mydb.close()
