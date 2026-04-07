import csv

rows = [
    ['order_id', 'customer', 'amount', 'country'],
    [1, 'Lexi', 120.5, "India"],
    [2, 'Chill', 75.0, "US"],
    [3, 'Harry', 200.0, "US"]
]

with open('orders.csv', 'w', newline="") as f:
    writer = csv.writer(f)
    writer.writerows(rows)