# Expense Tracker - Installment 7: remembers and never crashes


def print_banner():
    """Print the program banner."""
    print("========================================")
    print("  EXPENSE TRACKER - Installment 7")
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
    print(f"Made by: {name} | Installment 7")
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


def load_expenses():
    """Load expenses from expenses.csv if it exists and return the list."""
    expenses = []
    try:
        file = open("expenses.csv", "r")
    except FileNotFoundError:
        print("No saved expenses yet.")
        return expenses

    for line in file:
        cleaned = line.strip()
        if cleaned == "":
            continue
        parts = cleaned.split(",")
        if len(parts) != 3:
            continue
        item = parts[0].strip().replace(",", "")
        amount = float(parts[1].strip())
        category = parts[2].strip().lower()
        expenses.append({"item": item, "amount": amount, "category": category})
    file.close()

    print(f"Loaded {len(expenses)} saved expenses.")
    return expenses


def save_expenses(expenses):
    """Write all expense records to expenses.csv."""
    file = open("expenses.csv", "w")
    for record in expenses:
        file.write(f"{record['item']},{record['amount']},{record['category']}\n")
    file.close()


def ask_number(prompt):
    """Ask until the user types a number and return it as a float."""
    while True:
        raw = input(prompt).strip()
        try:
            return float(raw)
        except ValueError:
            print("Please enter a number, e.g. 4.50")


def add_expense(expenses):
    """Ask for an expense, clean it, append it, and save to expenses.csv."""
    item = input("Item? ").strip().replace(",", "")
    amount = ask_number("Amount? ")
    category = input("Category? ").strip().lower()

    expenses.append({"item": item, "amount": amount, "category": category})
    save_expenses(expenses)
    print(size_message(amount))


def show_expenses(expenses):
    """Print every saved expense numbered with tab-aligned amounts."""
    if len(expenses) == 0:
        print("No expenses yet.")
        return

    index = 1
    for record in expenses:
        print(f"{index}. {record['item']} ({record['category']}):\t${record['amount']:.2f}")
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
    print(f"Subtotal: ${subtotal:.2f}")
    print(f"Tax ({tax_percent:.1f}%): ${tax:.2f}")
    print(f"Grand total: ${grand_total:.2f}")

    if grand_total > budget:
        print(f"Over budget by ${grand_total - budget:.2f}!")
    elif grand_total > budget * 0.9:
        print(f"Careful: only ${budget - grand_total:.2f} left.")
    else:
        print(f"Within budget. ${budget - grand_total:.2f} left.")


def main():
    """Run the expense tracker menu loop."""
    print_banner()
    expenses = load_expenses()

    name = input("What's your name? ").strip().title()
    tax_percent = ask_number("Tax rate %? ")
    budget = ask_number("Your budget? ")
    print(f"Welcome, {name}!")

    while True:
        print_menu()
        choice = input("Choose 1-4: ").strip()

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