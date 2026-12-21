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


