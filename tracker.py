# Expense Tracker - Installment 6: every job a function


def print_banner():
    """Print the program banner."""
    print("========================================")
    print("  EXPENSE TRACKER - Installment 6")
    print("========================================")


def print_menu():
    """Print the main menu options."""
    print("\nMAIN MENU")
    print("[1] Add an expense")
    print("[2] View all expenses")
    print("[3] Show total spent")
    print("[4] Exit")


def print_footer(name):
    """Print the closing footer."""
    print("----------------------------------------")
    print(f"Made by: {name} | Installment 6")
    print("========================================")


def calculate_tax(subtotal, tax_percent):
    """Return the tax amount for a subtotal and tax percentage."""
    return subtotal * (tax_percent / 100)


def size_message(amount):
    """Return the size message for an expense amount."""
    if amount > 200:
        return "Huge expense - are you sure?"
    if amount > 100:
        return "Big expense."
    if amount > 50:
        return "Moderate expense."
    return "Small expense."


def add_expense(expenses):
    """Ask for one expense record and append it to expenses."""
    item = input("Item? ")
    amount = float(input("Amount? "))
    category = input("Category? ")
    expenses.append({"item": item, "amount": amount, "category": category})
    print(size_message(amount))


def show_expenses(expenses):
    """Print every saved expense numbered with tab-aligned amounts."""
    if len(expenses) == 0:
        print("No expenses yet.")
        return

    index = 1
    for record in expenses:
        print(f"{index}. {record['item']} ({record['category']}):\t${record['amount']}")
        index += 1


def show_total(expenses, tax_percent, budget):
    """Print the count, totals, and budget verdict from expenses."""
    count = len(expenses)
    subtotal = 0.0
    for record in expenses:
        subtotal += record["amount"]

    tax = calculate_tax(subtotal, tax_percent)
    grand_total = subtotal + tax

    print(f"Expenses: {count}")
    print(f"Subtotal: ${subtotal}")
    print(f"Tax ({tax_percent}%): ${tax}")
    print(f"Grand total: ${grand_total}")

    if grand_total > budget:
        print(f"Over budget by ${grand_total - budget}!")
    elif grand_total > budget * 0.9:
        print(f"Careful: only ${budget - grand_total} left.")
    else:
        print(f"Within budget. ${budget - grand_total} left.")


def main():
    """Run the expense tracker menu loop."""
    print_banner()
    name = input("What's your name? ")
    tax_percent = float(input("Tax rate %? "))
    budget = float(input("Your budget? "))
    print(f"Welcome, {name}!")

    expenses = []

    while True:
        print_menu()
        choice = input("Choose 1-4: ")

        if choice == "1":
            add_expense(expenses)
        elif choice == "2":
            show_expenses(expenses)
        elif choice == "3":
            show_total(expenses, tax_percent, budget)
        elif choice == "4":
            print(f"Goodbye, {name}!")
            print_footer(name)
            break
        else:
            print("Please choose 1, 2, 3 or 4.")


main()