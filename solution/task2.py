bill = 100.00
friends = 3

share = round(bill / friends, 2)

print("Each friend pays:", share)

total = share * friends

print("Total collected:", total)

missing = bill - total

print("Missing amount:", round(missing, 2))