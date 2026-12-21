import json
import csv
def to_csv(inv):
    with open("D:\\Python_Hackathon\\inventory.csv",'r') as f:
        reader=csv.DictReader(f)
        fields = reader.fieldnames
    with open("D:\\Python_Hackathon\\inventory.csv",'w',newline="") as dest:
        writer=csv.DictWriter(dest,fieldnames=fields)
        writer.writeheader()
        writer.writerows(inv)
def to_json():
    with open("D:\\Python_Hackathon\\bills.json",'r') as f:
        d=json.load(f)
    #call satish func and save new_bill
    new_bill=process_prescription()
    d['bills'].append(new_bill)
    with open("D:\\Python_Hackathon\\bills.json",'w') as f:
        json.dump(d,f)
def inv_rep():
    with open("D:\\Python_Hackathon\\inventory.csv",'r') as f:
        with open("D:\\Python_Hackathon\\bills.json",'r') as f1:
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
