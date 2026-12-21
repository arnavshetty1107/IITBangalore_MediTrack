
"""
csv file format-
name-inventory.csv
with open()...
fr=csv.DictReader(f)
fields=fr.fieldnames
id-str
name-str
category-str
price-float
quantity-int
expiry-str
"""


import json
import csv
def analytics():
    with open('bills.json','r') as f:
        d=json.load(f)
    f_bills=d['bills']
    su=[]
    d1={}
    num_sales=0

    for bill in f_bills:
        for i in range(len(bill['medi_id'])):
            t=(bill['medi_id'][i],bill['medi_name'][i])
            if t not in d1:
                d1[t]=int(bill['freq'][i])
            else:
                d1[t]+=int(bill['freq'][i])
        su+=[int(bill['tc'])]
        num_sales+=1
    total_pharmacy_sales=sum(su)
    val_ord=sorted(list(d1.values()),reverse=True)
    high_freq=[]
    if val_ord:
        if len(val_ord)<3:
            for i in range(len(val_ord)):
                for j in d1:
                    if d1[j]==val_ord[i] and {j: d1[j]} not in high_freq:
                        high_freq.append({j:d1[j]})
        else:
            val_ord_3=val_ord[0:3]
            for i in range(len(val_ord)):
                    for j in d1:
                        if d1[j]==val_ord[i] and {j: d1[j]} not in high_freq:
                            high_freq.append({j:d1[j]})
    if len(high_freq)>3:
        high_freq=high_freq[0:3]
    average_bill_amount=total_pharmacy_sales/num_sales if num_sales else 0

    highest_sales=0
    medi=()
    cat={}
    low_stock=[]
    with open('inventory.csv','r',newline='') as f:
        fr=csv.DictReader(f)
        fields=fr.fieldnames
        for i in fr:
            t=(i['id'],i['name'])
            qty_sold=d1[t] if t in d1 else 0
            t_price=qty_sold*float(i['price'])
            if t_price>highest_sales:
                highest_sales=t_price
                medi=t
            if int(i['quantity'])<=10:
                low_stock.append((t))
            if i['category'] in cat:
                t1=list(t)+[i['quantity'],i['expiry']]
                cat[i['category']].append(t1)
            else:
                t1=list(t)+[i['quantity'],i['expiry']]
                cat[i['category']]=[t1]
    out="Summary of inventory by category: \n"
    for i in cat:
        out+=f"Category : {i} \n"
        for j in cat[i]:
            out+=f"Medicine ID: {j[0]}, Medicine name: {j[1]}, has quantity: {j[2]} and expires on {j[3]} \n"

    return (high_freq,total_pharmacy_sales,average_bill_amount,medi,low_stock,out)
inventory = []
def sync_inventory():
    inventory.clear()
    with open("inventory.csv",'r',newline="") as f:
        reader=csv.DictReader(f)
        for row in reader:
            row["id"]=int(row["id"])
            row["price"]=float(row["price"])
            row["quantity"]=int(row["quantity"])
            inventory.append(row)
sync_inventory()

def add_med():
    med_id = int(input("Enter the medicine ID: "))

    for med in inventory:
        if med["id"] == med_id:
            print("This medicine already exists.")
            return

    med_name = input("Enter the name of medicine: ")
    med_cat = input("Enter the name of the category: ")
    med_price = float(input("Enter the price of medicine per unit: "))
    med_qty = int(input("Enter the quantity of medicines: "))
    med_expiry = input("Enter expiry date in format DD-MM-YYYY: ")

    medicines = {
        "id": med_id,
        "name": med_name,
        "category": med_cat,
        "price": med_price,
        "quantity": med_qty,
        "expiry": med_expiry
    }
    inventory.append(medicines)
    print("Added to inventory.")

def display_med():
    if len(inventory) == 0:
        print("No medicines found.")
        return
    for med in inventory:
        print(f"Medicine ID: {med['id']} | Name: {med['name']} | Category: {med['category']} | Price: ₹{med['price']} | Qty: {med['quantity']} | Expiry: {med['expiry']}")

def search_med():
    search = input("Enter Medicine ID or Name to search: ")

    for med in inventory:
        if str(med["id"]) == search or med["name"].lower() == search.lower():
            print(f"Found - ID: {med['id']} | Name: {med['name']} | Category: {med['category']} | Price: ₹{med['price']} | Qty: {med['quantity']} | Expiry: {med['expiry']}")
            return
    print("Search medicine is not found.")

def update_med_qty():
    med_id = int(input("Enter the ID for which quantity has to be updated: "))
    for med in inventory:
        if med["id"] == med_id:
            new_med_qty = int(input("Enter the new quantity: "))
            med["quantity"] = new_med_qty
            print("Quantity updated successfully.")
            return
    print("Medicine ID not found.")

def med_low_stock():
    low_stock = []
    for med in inventory:
        if med["quantity"] < 10:
            low_stock.append(med)
            
    if len(low_stock) == 0:
        print("No element has low stock.")
        return
        
    for med in low_stock:
        print(f"Low stock - ID: {med['id']} | Name: {med['name']} | Qty: {med['quantity']}")

def check_med_expiry():
    today_date = input("Enter today's date in DD-MM-YYYY format: ")
    tdate, tmonth, tyear = today_date.split("-")
    today_days = int(tyear) * 365 + int(tmonth) * 30 + int(tdate)

    for med in inventory:
        edate, emonth, eyear = med["expiry"].split("-")
        exp_days = int(eyear) * 365 + int(emonth) * 30 + int(edate)
        days_left = exp_days - today_days

        if days_left < 0:
            print(f"{med['name']} is expired.")
        elif days_left < 30:
            print(f"{med['name']} is expiring in {days_left} days.")
        else:
            print(f"{med['name']} is not expired or expiring within 30 days.")

def menu():
    while True:
        print("\n1. Add a Medicine")
        print("2. Display all medicines")
        print("3. Search medicine")
        print("4. Update quantity")
        print("5. Low stock medicines")
        print("6. Check expiry dates")
        print("7. Exit")

        choice = int(input("Enter your choice (1-7): "))

        if choice == 1:
            add_med()
            to_csv(inventory)
        elif choice == 2:
            display_med()
        elif choice == 3:
            search_med()
        elif choice == 4:
            update_med_qty()
            to_csv(inventory)
        elif choice == 5:
            med_low_stock()
        elif choice == 6:
            check_med_expiry()
        elif choice == 7:
            print("Exiting...")
            break
        else:
            print("Invalid choice")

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
    sync_inventory()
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

def to_csv(inv):
    with open("inventory.csv",'r') as f:
        reader=csv.DictReader(f)
        fields = reader.fieldnames
    with open("inventory.csv",'w',newline="") as dest:
        writer=csv.DictWriter(dest,fieldnames=fields)
        writer.writeheader()
        writer.writerows(inv)
def to_json():
    with open("bills.json",'r') as f:
        d=json.load(f)
    #call satish func and save new_bill
    new_bill=process_prescription()
    if new_bill is not None:
        d['bills'].append(new_bill)
        with open("bills.json",'w') as f:
            json.dump(d,f)
def inv_rep():
    with open("inventory.csv",'r') as f:
        with open("bills.json",'r') as f1:
            c=0
            reader=csv.DictReader(f)
            fields=reader.fieldnames
            for row in reader:
                c+=1
            f.seek(0)
            reader=csv.DictReader(f)
            d=json.load(f1)
            print("-----------INVENTORY REPORT-----------")
            print("Total Medicines available :",c)
            print("Total Presecriptions processed :",len(d['bills']))
            t=analytics()
            print("Total Sales :",t[1])
            date=input("Enter todays date in DDMMYYYY")
            print("Expired medicines :")
            for row in reader:
                if int(date[4:])>int(row['expiry'][6:]) or (int(date[4:])==int(row['expiry'][6:]) and int(date[2:4])>int(row['expiry'][3:5])) or (int(date[4:])==int(row['expiry'][6:]) and int(date[2:4])==int(row['expiry'][3:5]) and int(date[:2])>int(row['expiry'][:2])):
                       print(row['id'],row['name'])
            print("Low-stock medicines :",t[4])
chk=True
while chk:
    print('Enter 1. for medicine inventory management, 2. for prescription processing, 3. pharmacy analytics, 4. for reports and data management 5. to exit')
    ch=int(input())
    if ch==1:
        menu()
    elif ch==2:
        to_json()
    elif ch==3:
        t=analytics()
        print('Top 3 frequently dispensed medicines : ',t[0])
        print('Total pharmacy sales: ',t[1])
        print('Highest sales value medicine: ',t[3])
        print('Average prescription amount: ',t[2])
        print('Low stock medicines : ',t[4])
        print(t[5])
    elif ch == 4:
        inv_rep()

    elif ch==5:
        chk=False
    else:
        print('Invalid input')
        continue
        
