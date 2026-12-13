# Expense Tracker - Installment 6
# Author: Cyrus Ballesteros
# A menu-driven console-based expense tracker. Every job is a function.


def print_banner():
    print("=" * 40)
    print("\tEXPENSE TRACKER")
    print("\tKnow where your money goes.")
    print("=" * 40)


def print_menu():
    menu = """
MAIN MENU
  [1] Add an expense
  [2] View all expenses
  [3] Show total spent
  [4] Exit
"""
    print(menu)


def print_footer(name):
    print(f"Goodbye, {name}!")
    print("-" * 40)
    print("Made by: Cyrus Ballesteros  |  Installment 6")
    print("=" * 40)


def calculate_tax(subtotal, tax_percent):
    return subtotal * (tax_percent / 100)


def size_message(amount):
    if amount > 200:
        return "Huge expense - are you sure?"
    elif amount > 100:
        return "Big expense."
    elif amount > 50:
        return "Moderate expense."
    else:
        return "Small expense."


def add_expense(expenses):
    item = input("Item? ")
    amount = float(input("Amount? "))
    category = input("Category? ")
    expenses.append({"item": item, "amount": amount, "category": category})
    print("  " + size_message(amount))


def show_expenses(expenses):
    if len(expenses) == 0:
        print("No expenses yet.")
    else:
        number = 1
        for expense in expenses:
            print(f"  {number}. {expense['item']} ({expense['category']}):      ${expense['amount']}")
            number += 1


def show_total(expenses, tax_percent, budget):
    count = len(expenses)
    subtotal = 0
    for expense in expenses:
        subtotal += expense["amount"]

    tax = calculate_tax(subtotal, tax_percent)
    total = subtotal + tax
    over_budget = total > budget

    print(f"  Expenses:\t{count}")
    print(f"  Subtotal:\t₱{subtotal:.1f}")
    print(f"  Tax ({tax_percent:.1f}%):\t₱{tax:.1f}")
    print(f"  Grand total:\t₱{total:.1f}")

    if over_budget:
        print(f"  Over budget by ₱{total - budget:.1f}!")
    elif total > budget * 0.90:
        print(f"  Careful: only ₱{budget - total:.1f} left.")
    else:
        print(f"  Within budget. ₱{budget - total:.1f} left.")


def main():
    expenses = []

    print_banner()

    name = input("What's your name? ")
    tax_percent = float(input("Tax rate %? "))
    budget = float(input("Your budget? "))

    print(f"Welcome, {name}!")
    print()

    choice = ""
    while choice != "4":
        print_menu()
        choice = input("Choose 1-4: ")

        if choice == "1":
            add_expense(expenses)
        elif choice == "2":
            show_expenses(expenses)
        elif choice == "3":
            show_total(expenses, tax_percent, budget)
        elif choice == "4":
            pass
        else:
            print("  Please choose 1, 2, 3 or 4.")

    print_footer(name)


main()