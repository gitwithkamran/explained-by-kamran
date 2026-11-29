cart = [12.50, 7.99, 3.25]
total = 0
for item in cart:
    total = total + item
print("Subtotal:", round(total, 2))
print("With 21% VAT:", add_vat(total))
