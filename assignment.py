def read_amount(text):     #It checks the amount and returns as an integer
    text = text.strip()
    if not text.isdigit():
        raise ValueError("amount must be a whole number")
    if int(text) < 1 or int(text) > 6:
        raise ValueError("amount must be from 1 to 6")
    return int(text)

def sell(stock, tea, amount):
    left = stock[tea]
    if amount > left:
        raise ValueError(f"only {left} left")
    stock[tea] -= amount

def handle_line(stock, line):
    parts = line.split(":")
    if len(parts) != 2:
        raise ValueError("use the format 'tea: amount'")
    tea = parts[0].strip().lower()
    amount = read_amount(parts[-1])
    sell(stock, tea, amount)
    return (tea, amount)

stock = {"green": 4, "black": 4, "herbal": 3, "fruit": 6}
sold = {}
accepted = 0
rejected = 0

while True:
    sale = input("Enter a sale: ")
    if sale.strip().lower() == "done":
        break
    try:
        tea, amount = handle_line(stock, sale)
        sold[tea] = sold.get(tea, 0) + amount
        accepted += 1
        print(f"{sale} -> sold")
    except ValueError as error:
        rejected += 1
        print(f"{sale} -> {error}")
    except KeyError as error:
        rejected += 1
        print(f"{sale} -> unknown tea {error}")

print(f"Accepted sales: {accepted}")
print(f"Rejected sales: {rejected}")

if not sold:
        print(f"Sold: none")
else:
    print("Sold: ")
    for tea, quantity in sold.items():
        print(f"  {tea}: {quantity}")

best = None
count = 0
for tea, quantity in sold.items():
    if quantity > count:
        best = tea
        count = quantity
print(f"Best seller: {best} ({count} boxes)")

out = []
for tea, quantity in stock.items():
    if quantity == 0:
        out.append(tea)
if not out:
    print("Out of stock: none")
else:
    print(f"Out of stock: {", ".join(out)}")