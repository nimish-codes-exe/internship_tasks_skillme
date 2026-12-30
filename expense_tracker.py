
import csv

def load_expenses(path):
    expenses = []

    with open(path, "r", newline="", encoding="utf-8") as data:
        reader = csv.DictReader(data)

        for row in reader:
            row["amount"] = float(row["amount"])
            expenses.append(row)

    return expenses


def net_expenses(expenses):
    total = 0

    for row in expenses:
        total += row["amount"]

    return total

def expenses_by_categories(expenses):
    total = {}

    for row in expenses:
        category = row["category"]
        amount = row["amount"]

        if category in total:
            total[category] += amount
        else:
            total[category] = amount

    return total

def biggest_expense(expenses):
    if not expenses:
        return None

    biggest = expenses[0]

    for row in expenses:
        if row["amount"] > biggest["amount"]:
            biggest = row

    return biggest


def show_expenses(expenses):
    print("\n" + "=" * 70)
    print(f'{"DATE":<12} {"CATEGORY":<15} {"DESCRIPTION":<22} {"AMOUNT":>10}')
    print("-" * 70)

    for expense in expenses:
        print(
            f'{expense["date"]:<12} '
            f'{expense["category"]:<15} '
            f'{expense["description"]:<22} '
            f'{expense["amount"]:>10.2f}'
        )

    print("=" * 70)


def show_category_totals(expenses):
    category_totals = expenses_by_categories(expenses)

    print("\n" + "=" * 35)
    print(f'{"CATEGORY":<20} {"TOTAL":>12}')
    print("-" * 35)

    for category, amount in category_totals.items():
        print(f"{category:<20} {amount:>12.2f}")

    print("-" * 35)
    print(f'{"GRAND TOTAL":<20} {net_expenses(expenses):>12.2f}')
    print("=" * 35)


def main():

    expenses = load_expenses("data/expenses.csv")

    if not expenses:
        print("No expenses found.")
        return

    while True:

        print("\n========== EXPENSE TRACKER ==========")
        print("1. Show all expenses")
        print("2. Show total spending")
        print("3. Show category-wise totals")
        print("4. Show biggest expense")
        print("5. Quit")

        choice = input("\nEnter your choice: ")

        if choice == "1":
            show_expenses(expenses)

        elif choice == "2":
            print(f"\nTotal spending: Rs. {net_expenses(expenses):.2f}")

        elif choice == "3":
            show_category_totals(expenses)

        elif choice == "4":
            biggest = biggest_expense(expenses)

            print("\nBIGGEST EXPENSE")
            print(f'Date: {biggest["date"]}')
            print(f'Category: {biggest["category"]}')
            print(f'Description: {biggest["description"]}')
            print(f'Amount: Rs. {biggest["amount"]:.2f}')

        elif choice == "5":
            print("Thank you for using Expense Tracker!")
            break

        else:
            print("Invalid choice. Try again.")


if __name__ == "__main__":
    main()
