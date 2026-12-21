import csv

def process_prescription():
    inventory = []
    with open("inventory.csv", "r", newline="") as f:
        reader = csv.DictReader(f)
        for i in reader:
            inventory.append(i)
    prescription_id = input("Enter Prescription ID: ")
    patient_name = input("Enter Patient Name: ")
    today = input("Enter today's date (DD-MM-YYYY): ")
    day, month, year = today.split("-")
    today = year + "-" + month + "-" + day
    number = int(input("How many medicines do you want? "))
    if number <= 0:
        print("Enter at least one medicine.")
        return None
    items = []
    total = 0
    for i in range(number):
        print("\nMedicine", i + 1)
        medicine_id = input("Enter Medicine ID: ")
        required_qty = int(input("Enter Required Quantity: "))
        if required_qty <= 0:
            print("Invalid quantity.")
            return None
        medicine = None
        for item in inventory:
            if item["id"] == medicine_id:
                medicine = item
                break
        if medicine is None:
            print("Medicine not found.")
            return None
        day, month, year = medicine["expiry"].split("-")
        expiry = year + "-" + month + "-" + day
        if expiry <= today:
            print("Medicine is expired.")
            return None
        available_qty = int(medicine["quantity"])
        if required_qty > available_qty:
            print("Insufficient stock.")
            print("Available quantity:", available_qty)
            return None
        price = float(medicine["price"])
        amount = round(price * required_qty, 2)
        total = round(total + amount, 2)
        items.append({"medi_id": medicine_id, "med_name": medicine["name"],
                      "freq": required_qty, "price": price, "amount": amount})
        medicine["quantity"] = str(available_qty - required_qty)
    with open("inventory.csv", "w", newline="") as file:
        fields = ["id", "name", "category", "price", "quantity", "expiry"]
        writer = csv.DictWriter(file, fieldnames=fields)
        writer.writeheader()
        writer.writerows(inventory)
    bill = {"prescription_id": prescription_id, "patient": patient_name,
            "items": items, "total": total}
    print("\n------ Prescription Summary ------")
    print("Prescription ID:", prescription_id)
    print("Patient Name:", patient_name)
    for item in items:
        print("Medicine Name:", item["med_name"])
        print("Quantity:", item["freq"])
        print("Price per Unit:", item["price"])
        print("Amount:", format(item["amount"], ".2f"))
    print("Total Bill Amount:", format(total, ".2f"))
    return bill

bill = process_prescription()
