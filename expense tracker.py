
import json
from datetime import datetime
from pathlib import Path

class Expense:
    def __init__(self, id, title, amount, date):
        self.id = id
        self.title = title
        self.amount = amount
        self.date = date

    def to_dict(self):
        return {
            "id": self.id,
            "title": self.title,
            "amount": self.amount,
            "date": self.date
        }
class ExpenseTracker:
    def __init__(self):
        self.file = Path("expenses.json")
        self.expenses = []
        self.load()
        self.next_id = max(
            (e.id for e in self.expenses), default=0
        ) + 1

    def load(self):
        if self.file.exists():
            with open(self.file, "r") as f:
                data = json.load(f)

            self.expenses = [
                Expense(
                    item["id"], item["title"],item["amount"], item["date"]
                )
                for item in data
            ]
    def save(self):
        with open(self.file, "w") as f:
            json.dump(
                [e.to_dict() for e in self.expenses],
                f, indent=4
            )
    def add(self,title,amount,date):
        expense = Expense(self.next_id, title, amount, date)
        self.expenses.append(expense)
        self.next_id += 1
        self.save()
        print("Expense added successfully!")

    def search(self, id):
        for expense in self.expenses:
            if expense.id == id:
                return expense
        return None

    def delete(self,id):
        expense = self.search(id)

        if expense:
            self.expenses.remove(expense)
            self.save()
            print("Expense deleted successfully!")
        else:
            print("Expense not found.")
    def show_all(self):
        if not self.expenses:
            print("No expenses found.")
            return

        for e in self.expenses:
            print(
                f"ID: {e.id} | {e.title} | "
                f"Rs.{e.amount:.2f} | {e.date}"
            )
    def monthly_summary(self, month):
        items = [
            e for e in self.expenses
            if e.date.startswith(month)
        ]

        if not items:
            print("No expenses found for this month.")
            return

        total = sum(e.amount for e in items)
        print("Number of expenses:", len(items))
        print(f"Total: Rs.{total:.2f}")
        print(f"Average: Rs.{total / len(items):.2f}")
        
        
def read_date():
    while True:
        date = input("Enter date (YYYY-MM-DD): ")
        try:
            datetime.strptime(date, "%Y-%m-%d")
            if len(date) == 10:
                return date
        except ValueError:
            pass
        print("Invalid Date.Try again")


def main():
    tracker = ExpenseTracker()

    while True:
        print("\n--- EXPENSE TRACKER ---")
        print("1.Add Expense")
        print("2.Search Expense")
        print("3.Delete Expense")
        print("4.Show All Expenses")
        print("5.Monthly Summary")
        print("6.Exit")

        choice = input("Enter choice: ")

        try:
            if choice == "1":
                title = input("Enter your title").strip()
                if not title:
                    print("Title cannot be empty.")
                    continue

                amount = float(input("Enter amount: "))
                if amount <= 0:
                    print("amount must be greater than zero")
                    continue

                date = read_date()
                tracker.add(title, amount, date)

            elif choice == "2":
                id = int(input("Enter expense ID: "))
                expense = tracker.search(id)

                if expense:
                    print(expense.to_dict())
                else:
                    print("Expense not found.")

            elif choice == "3":
                id = int(input("Enter expense ID: "))
                tracker.delete(id)

            elif choice == "4":
                tracker.show_all()

            elif choice == "5":
                month = input("Enter month (YYYY-MM): ")
                datetime.strptime(month, "%Y-%m")
                tracker.monthly_summary(month)

            elif choice == "6":
                print("Thank you!")
                break

            else:
                print("Invalid choice.")

        except ValueError:
            print("Invalid input. Please try again.")
        except (OSError, json.JSONDecodeError) as error:
            print("File error:", error)


if __name__ == "__main__":
    main()

