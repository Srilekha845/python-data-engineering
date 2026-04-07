orders = [
    {"order_id": 1, "country": "US"},
    {"order_id": 2, "country": "India"},
    {"order_id": 3, "country": "India"}
]

in_orders= []

for order in orders:
    if order["country"] == "India":
        in_orders.append(order)
print(in_orders)