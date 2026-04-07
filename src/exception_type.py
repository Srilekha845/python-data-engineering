try:
    amount = '10'
    total = amount + 5
except TypeError: 
    amount = int(amount)
    total = amount + 5
print(total)