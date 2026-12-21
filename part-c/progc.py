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

