import csv
import json

FIELDS = ["id", "name", "category", "price", "quantity", "expiry"]


def initialize_files():
    with open("inventory.csv", "a+", newline="", encoding="utf-8") as file:
        file.seek(0)
        if not file.read():
            csv.DictWriter(file, fieldnames=FIELDS).writeheader()
    with open("bills.json", "a+", encoding="utf-8") as file:
        file.seek(0)
        if not file.read():
            json.dump({"bills": []}, file)


def load_inventory():
    inventory = []
    with open("inventory.csv", "r", newline="", encoding="utf-8") as file:
        for row in csv.DictReader(file):
            row["price"] = float(row["price"])
            row["quantity"] = int(row["quantity"])
            inventory.append(row)
    return inventory


def save_inventory(inventory):
    with open("inventory.csv", "w", newline="", encoding="utf-8") as file:
        writer = csv.DictWriter(file, fieldnames=FIELDS)
        writer.writeheader()
        writer.writerows(inventory)


def load_bills():
    with open("bills.json", "r", encoding="utf-8") as file:
        data = json.load(file)
    return data["bills"] if isinstance(data, dict) else data


def save_bills(bills):
    with open("bills.json", "w", encoding="utf-8") as file:
        json.dump({"bills": bills}, file, indent=4)


def read_number(prompt, minimum=0):
    value = input(prompt).strip()
    while not value.isdecimal() or int(value) < minimum:
        print("Enter a whole number of at least", minimum)
        value = input(prompt).strip()
    return int(value)


def read_price():
    value = input("Price per unit: ").strip()
    while not value.replace(".", "", 1).isdecimal():
        print("Enter a non-negative price.")
        value = input("Price per unit: ").strip()
    return float(value)


def date_parts(text):
    parts = text.split("-")
    if len(parts) != 3 or [len(p) for p in parts] != [2, 2, 4]:
        return None
    if not all(p.isdecimal() for p in parts):
        return None
    day, month, year = map(int, parts)
    if year < 1 or month < 1 or month > 12:
        return None
    leap = year % 4 == 0 and (year % 100 != 0 or year % 400 == 0)
    days = [31, 29 if leap else 28, 31, 30, 31, 30, 31, 31, 30, 31, 30, 31]
    if day < 1 or day > days[month - 1]:
        return None
    return day, month, year


def day_number(text):
    day, month, year = date_parts(text)
    previous_year = year - 1
    count = 365 * previous_year + previous_year // 4 - previous_year // 100 + previous_year // 400
    leap = year % 4 == 0 and (year % 100 != 0 or year % 400 == 0)
    days = [31, 29 if leap else 28, 31, 30, 31, 30, 31, 31, 30, 31, 30, 31]
    return count + sum(days[:month - 1]) + day


def read_date(prompt):
    value = input(prompt).strip()
    while date_parts(value) is None:
        print("Enter a valid date in DD-MM-YYYY format.")
        value = input(prompt).strip()
    return value


def find_medicine(inventory, medicine_id):
    for medicine in inventory:
        if medicine["id"] == medicine_id:
            return medicine
    return None


def display_medicine(medicine):
    print("ID:", medicine["id"], "| Name:", medicine["name"],
          "| Category:", medicine["category"], "| Price:", medicine["price"],
          "| Quantity:", medicine["quantity"], "| Expiry:", medicine["expiry"])


def add_medicine():
    inventory = load_inventory()
    medicine_id = str(read_number("Medicine ID: ", 1))
    if find_medicine(inventory, medicine_id) is not None:
        print("Medicine ID already exists.")
        return
    name = input("Medicine name: ").strip()
    category = input("Category: ").strip()
    price = read_price()
    quantity = read_number("Quantity: ")
    expiry = read_date("Expiry date (DD-MM-YYYY): ")
    inventory.append({"id": medicine_id, "name": name, "category": category,
                      "price": price, "quantity": quantity, "expiry": expiry})
    save_inventory(inventory)
    print("Medicine added.")


def display_inventory():
    inventory = load_inventory()
    if not inventory:
        print("Inventory is empty.")
    for medicine in inventory:
        display_medicine(medicine)


def search_medicine():
    search = input("Enter medicine ID or name: ").strip().lower()
    found = False
    for medicine in load_inventory():
        if medicine["id"].lower() == search or medicine["name"].lower() == search:
            display_medicine(medicine)
            found = True
    if not found:
        print("Medicine not found.")


def update_quantity():
    inventory = load_inventory()
    medicine = find_medicine(inventory, input("Medicine ID: ").strip())
    if medicine is None:
        print("Medicine not found.")
        return
    medicine["quantity"] = read_number("New quantity: ")
    save_inventory(inventory)
    print("Quantity updated.")


def low_stock():
    found = False
    for medicine in load_inventory():
        if medicine["quantity"] < 10:
            display_medicine(medicine)
            found = True
    if not found:
        print("No low-stock medicines.")


def check_expiry():
    today = day_number(read_date("Today's date (DD-MM-YYYY): "))
    found = False
    for medicine in load_inventory():
        days_left = day_number(medicine["expiry"]) - today
        if days_left <= 0:
            print(medicine["name"], "is expired.")
            found = True
        elif days_left <= 30:
            print(medicine["name"], "expires in", days_left, "days.")
            found = True
    if not found:
        print("No expired or near-expiry medicines.")


def process_prescription():
    inventory = load_inventory()
    if not inventory:
        print("Inventory is empty.")
        return None
    bills = load_bills()
    prescription_id = input("Prescription ID: ").strip()
    if not prescription_id or any(b.get("prescription_id", b.get("bill_id")) == prescription_id for b in bills):
        print("Prescription ID is empty or already exists.")
        return None
    patient_name = input("Patient name: ").strip()
    today = day_number(read_date("Today's date (DD-MM-YYYY): "))
    number = read_number("How many medicines? ", 1)
    items = []
    total = 0
    for i in range(number):
        print("Medicine", i + 1)
        medicine_id = input("Medicine ID: ").strip()
        quantity = read_number("Required quantity: ", 1)
        medicine = find_medicine(inventory, medicine_id)
        if medicine is None:
            print("Medicine not found.")
            return None
        if day_number(medicine["expiry"]) <= today:
            print("Medicine is expired.")
            return None
        if quantity > medicine["quantity"]:
            print("Insufficient stock. Available:", medicine["quantity"])
            return None
        price = medicine["price"]
        amount = round(price * quantity, 2)
        total = round(total + amount, 2)
        items.append({"medi_id": medicine_id, "med_name": medicine["name"],
                      "freq": quantity, "price": price, "amount": amount})
        medicine["quantity"] -= quantity
    bill = {"prescription_id": prescription_id, "patient": patient_name,
            "items": items, "total": total}
    save_inventory(inventory)
    print("------ Prescription Summary ------")
    print("Prescription ID:", prescription_id)
    print("Patient:", patient_name)
    for item in items:
        print(item["med_name"], "| Quantity:", item["freq"],
              "| Price:", item["price"], "| Amount:", format(item["amount"], ".2f"))
    print("Total bill:", format(total, ".2f"))
    return bill


def record_prescription():
    bill = process_prescription()
    if bill is not None:
        bills = load_bills()
        bills.append(bill)
        save_bills(bills)
        print("Prescription saved.")


def analytics():
    bills = load_bills()
    inventory = load_inventory()
    quantities = {}
    sales = {}
    names = {}
    total = 0
    for bill in bills:
        if "items" in bill:
            total += float(bill["total"])
            for item in bill["items"]:
                medicine_id = str(item["medi_id"])
                names[medicine_id] = item["med_name"]
                quantities[medicine_id] = quantities.get(medicine_id, 0) + int(item["freq"])
                sales[medicine_id] = sales.get(medicine_id, 0) + float(item["amount"])
        else:
            total += float(bill["tc"])
            for i in range(len(bill["medi_id"])):
                medicine_id = str(bill["medi_id"][i])
                names[medicine_id] = bill["medi_name"][i]
                quantity = int(bill["freq"][i])
                quantities[medicine_id] = quantities.get(medicine_id, 0) + quantity
                medicine = find_medicine(inventory, medicine_id)
                if medicine is not None:
                    sales[medicine_id] = sales.get(medicine_id, 0) + quantity * medicine["price"]
    top = sorted(quantities, key=quantities.get, reverse=True)[:3]
    highest = max(sales, key=sales.get) if sales else None
    categories = {}
    for medicine in inventory:
        category = medicine["category"]
        categories[category] = categories.get(category, 0) + medicine["quantity"]
    return {"top": [(names[mid], quantities[mid]) for mid in top],
            "total": round(total, 2), "average": round(total / len(bills), 2) if bills else 0,
            "highest": (names[highest], round(sales[highest], 2)) if highest else None,
            "categories": categories}


def show_analytics():
    data = analytics()
    print("Top 3 medicines:", data["top"])
    print("Total sales:", format(data["total"], ".2f"))
    print("Highest sales value:", data["highest"])
    print("Average prescription amount:", format(data["average"], ".2f"))
    print("Low stock:")
    low_stock()
    print("Inventory quantity by category:", data["categories"])


def generate_report():
    inventory = load_inventory()
    today = day_number(read_date("Today's date (DD-MM-YYYY): "))
    data = analytics()
    lines = ["MediTrack Report",
             "Medicines available: " + str(sum(1 for m in inventory if m["quantity"] > 0)),
             "Prescriptions processed: " + str(len(load_bills())),
             "Total sales: " + format(data["total"], ".2f"), "Expired medicines:"]
    for medicine in inventory:
        if day_number(medicine["expiry"]) <= today:
            lines.append(medicine["name"])
    lines.append("Low-stock medicines:")
    for medicine in inventory:
        if medicine["quantity"] < 10:
            lines.append(medicine["name"] + " - " + str(medicine["quantity"]))
    with open("report.txt", "w", encoding="utf-8") as file:
        file.write("\n".join(lines))
    print("Report saved to report.txt.")


def main():
    initialize_files()
    while True:
        print("\n1. Add medicine")
        print("2. Display inventory")
        print("3. Search medicine")
        print("4. Update quantity")
        print("5. Low stock")
        print("6. Check expiry")
        print("7. Process prescription")
        print("8. Pharmacy analytics")
        print("9. Generate report")
        print("0. Exit")
        choice = input("Enter choice: ").strip()
        if choice == "1":
            add_medicine()
        elif choice == "2":
            display_inventory()
        elif choice == "3":
            search_medicine()
        elif choice == "4":
            update_quantity()
        elif choice == "5":
            low_stock()
        elif choice == "6":
            check_expiry()
        elif choice == "7":
            record_prescription()
        elif choice == "8":
            show_analytics()
        elif choice == "9":
            generate_report()
        elif choice == "0":
            print("Goodbye!")
            break
        else:
            print("Invalid choice.")


if __name__ == "__main__":
    main()
