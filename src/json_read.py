import json

with open('orders.json', 'r') as f:
    data = json.load(f)

rows = []

for i in data["orders"]:
    for item in i['items']:
         rows.append({
             'order_id': i['id'],
             'sku': item['sku'],
             'qty': item['qty']
         })

print(rows)