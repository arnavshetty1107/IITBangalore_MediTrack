"""
in a bill-
bill_id=str()
pat_name=<name>
medi_name=[....]-> n medicine nam
medi_id=[....]-> n medicine ids
freq=[....]-> n elements, ith element corresponds to qty of ith element of medi_id
tc=int(<total sum of freq*priceofeachmedi>)
"""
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
        elif choice == 2:
            display_med()
        elif choice == 3:
            search_med()
        elif choice == 4:
            update_med_qty()
        elif choice == 5:
            med_low_stock()
        elif choice == 6:
            check_med_expiry()
        elif choice == 7:
            print("Exiting...")
            break
        else:
            print("Invalid choice")

