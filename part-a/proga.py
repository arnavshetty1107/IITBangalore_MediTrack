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
