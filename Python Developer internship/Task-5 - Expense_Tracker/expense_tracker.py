import sqlite3
from datetime import date, datetime


DATABASE = "expenses.db"


# Connect to the expense database
def connect_database():
    return sqlite3.connect(DATABASE)


# Create the expense table if it does not exist
def create_table():
    with connect_database() as connection:
        connection.execute("""
            CREATE TABLE IF NOT EXISTS expenses (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                amount REAL NOT NULL,
                category TEXT NOT NULL,
                description TEXT,
                expense_date TEXT NOT NULL
            )
        """)


# Add a new expense
def add_expense():
    try:
        amount = float(input("Enter expense amount: "))

        if amount <= 0:
            print("Please enter an amount greater than zero.")
            return

        category = input("Enter expense category: ").strip()

        if not category:
            print("Category cannot be empty.")
            return

        description = input("Enter expense description: ").strip()

        expense_date = input(
            "Enter date (YYYY-MM-DD) or press Enter for today: "
        ).strip()

        if not expense_date:
            expense_date = date.today().isoformat()
        else:
            datetime.strptime(expense_date, "%Y-%m-%d")

        with connect_database() as connection:
            connection.execute("""
                INSERT INTO expenses
                (amount, category, description, expense_date)
                VALUES (?, ?, ?, ?)
            """, (amount, category, description, expense_date))

        print("\nExpense added successfully!")

    except ValueError:
        print("Please enter a valid amount and date.")

    except sqlite3.Error as error:
        print("Database error:", error)


# Display all recorded expenses
def view_expenses():
    try:
        with connect_database() as connection:
            expenses = connection.execute("""
                SELECT * FROM expenses
                ORDER BY expense_date DESC, id DESC
            """).fetchall()

        if not expenses:
            print("\nNo expenses recorded yet.")
            return

        print("\n========== EXPENSE RECORDS ==========")

        for expense in expenses:
            print(f"\nID: {expense[0]}")
            print(f"Amount: Rs. {expense[1]:.2f}")
            print(f"Category: {expense[2]}")
            print(f"Description: {expense[3]}")
            print(f"Date: {expense[4]}")

        print("\n====================================")

    except sqlite3.Error as error:
        print("Unable to display expenses:", error)


# Delete an expense using its ID
def delete_expense():
    try:
        expense_id = int(input("Enter expense ID to delete: "))

        with connect_database() as connection:
            cursor = connection.execute(
                "DELETE FROM expenses WHERE id = ?",
                (expense_id,)
            )

            if cursor.rowcount > 0:
                print("Expense deleted successfully!")
            else:
                print("No expense found with that ID.")

    except ValueError:
        print("Please enter a valid expense ID.")

    except sqlite3.Error as error:
        print("Unable to delete expense:", error)


# Generate a monthly spending report
def monthly_report():
    try:
        month = input(
            "Enter month (YYYY-MM), or press Enter for current month: "
        ).strip()

        if not month:
            month = date.today().strftime("%Y-%m")

        datetime.strptime(month, "%Y-%m")

        with connect_database() as connection:

            total = connection.execute("""
                SELECT SUM(amount)
                FROM expenses
                WHERE strftime('%Y-%m', expense_date) = ?
            """, (month,)).fetchone()[0]

            categories = connection.execute("""
                SELECT category, SUM(amount)
                FROM expenses
                WHERE strftime('%Y-%m', expense_date) = ?
                GROUP BY category
                ORDER BY SUM(amount) DESC
            """, (month,)).fetchall()

        print(f"\n========== REPORT FOR {month} ==========")
        print(f"Total Spending: Rs. {total or 0:.2f}")

        if categories:
            print("\nCategory-wise Spending:")

            for category, amount in categories:
                print(f"{category}: Rs. {amount:.2f}")
        else:
            print("No expenses found for this month.")

        print("========================================")

    except ValueError:
        print("Please enter the month in YYYY-MM format.")

    except sqlite3.Error as error:
        print("Unable to generate report:", error)


# Main application
def main():
    create_table()

    print("====================================")
    print("       EXPENSE TRACKER SYSTEM")
    print("====================================")

    while True:
        print("\n1. Add Expense")
        print("2. View All Expenses")
        print("3. Delete Expense")
        print("4. Monthly Spending Report")
        print("5. Exit")

        choice = input("\nEnter your choice: ").strip()

        if choice == "1":
            add_expense()

        elif choice == "2":
            view_expenses()

        elif choice == "3":
            delete_expense()

        elif choice == "4":
            monthly_report()

        elif choice == "5":
            print("\nYour expense records are saved.")
            print("Thank you for using Expense Tracker!")
            break

        else:
            print("Invalid choice. Please select 1 to 5.")


if __name__ == "__main__":
    main()
