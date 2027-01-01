shop_name = input("Enter shop name: ")
product = input("Enter product name: ")
quantity = int(input("Enter quantity: "))
price = float(input("Enter price per item: "))

total = quantity * price

print("\n" + "=" * 36)
print(f"{shop_name:^36}")
print("=" * 36)
print(f"{'Product:':<18}{product}")
print(f"{'Quantity:':<18}{quantity}")
print(f"{'Unit Price:':<18}Rs. {price:.2f}")
print("-" * 36)
print(f"{'Total Amount:':<18}Rs. {total:.2f}")
print("=" * 36)
print(f"{'Thank you for shopping!':^36}")
print("=" * 36)