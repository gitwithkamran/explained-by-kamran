def add_vat(price, rate=0.21):
    return round(price * (1 + rate), 2)

print(add_vat(100))
print(add_vat(19.99))
