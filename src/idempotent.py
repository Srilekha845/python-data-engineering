def transformed_order(raw_orders):
    
    transformed = []

    for order in raw_orders:
        transformed.append({
            'order_id': order['order_id'],
            'amount': float(order["amount"]),
            'country': order['country'].upper()
        })
    return transformed

raw = [
    {'order_id': 1, 'amount': '100', 'country': 'US'},
    {'order_id': 2, 'amount': '200', 'country': 'India'}
]
transformed = transformed_order(raw)
print(transformed)
print(transformed_order(raw))