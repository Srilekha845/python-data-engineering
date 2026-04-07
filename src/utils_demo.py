from utils.transform import transformed_order
raw = [
    {'order_id': 1, 'amount': '100', 'country': 'US'},
    {'order_id': 2, 'amount': '200', 'country': 'India'}
]
transformed = transformed_order(raw)
print(transformed)