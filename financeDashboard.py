import json
from datetime import datetime
new_expense = {
    "category": "",
    "amount": 0,
    "date": ""
}
total_expenses = 0
choice = input("Do you want to add an expense? (yes/no): ")
while choice == "yes":
    category = input("Enter the category: ")
    str_amount = input("Enter the amount: ")
    date = input("Enter the date: ")
    amount = float(str_amount)
    if amount <= 0:
        print("Invalid amount")
        exit()
    if category == "":
        print("Invalid category")
        exit()
    pre_clean_date = date.replace(".", "/").replace("-", "/")
    clean_date = None
    formats = [
            # ISO / Standard
            "%Y-%m-%d",        # 2026-03-01
            "%Y/%m/%d",        # 2026/03/01
            "%Y.%m.%d",        # 2026.03.01

            # Day-Month-Year (European)
            "%d-%m-%Y",        # 01-03-2026
            "%d/%m/%Y",        # 01/03/2026
            "%d.%m.%Y",        # 01.03.2026

            # Month-Day-Year (American)
            "%m/%d/%Y",        # 03/01/2026
            "%m-%d-%Y",        # 03-01-2026
            "%m.%d.%Y",        # 03.01.2026

            # With 2-digit year
            "%d/%m/%y",        # 01/03/26
            "%m/%d/%y",        # 03/01/26
            "%y-%m-%d",        # 26-03-01

            # With month name
            "%d %B %Y",        # 01 March 2026
            "%B %d, %Y",       # March 01, 2026
            "%d %b %Y",        # 01 Mar 2026
            "%b %d, %Y",       # Mar 01, 2026

            # With time
            "%Y-%m-%d %H:%M:%S",   # 2026-03-01 14:30:00
            "%Y-%m-%dT%H:%M:%S",   # 2026-03-01T14:30:00  (ISO 8601)
            "%d/%m/%Y %H:%M",      # 01/03/2026 14:30
]

    for format in formats:
        try:
            clean_date = datetime.strptime(pre_clean_date, format).strftime("%Y-%m-%d")
            break
        except ValueError:
            continue

    new_expense["category"] = category
    new_expense["amount"] = amount
    new_expense["date"] = date
    try:
        with open("expenses.json", "r") as file:
            expenses_list = json.load(file)

    except FileNotFoundError:
        expenses_list = []

    expenses_list.append(new_expense)

    with open("expenses.json", "w") as file:
        json.dump(expenses_list, file)

try:
    with open("expenses.json", "r") as file:
        expenses_list = json.load(file)

except FileNotFoundError:
    expenses_list = []

sorted_expenses = sorted(expenses_list, key=lambda x: x["date"])

report = {}

for expense in sorted_expenses:
    month = expense["date"][:7]
    category = expense["category"]

    composite_key = f"{month}|{category}"
    if composite_key not in report:
        report[composite_key] = 0
    report[composite_key] += expense["amount"]

for key, total in sorted(report.items()):
    print(f"{key}: {total}")