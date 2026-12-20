from decimal import Decimal, ROUND_HALF_UP

bill = Decimal("1000")

tax = Decimal("16")
tip = Decimal("10")

# Calculate sales tax
tax_amount = bill * tax / 100

# Add tax to original bill
bill_after_tax = bill + tax_amount

# Calculate tip on the taxed bill
tip_amount = bill_after_tax * tip / 100

# Calculate final bill
final_bill = bill_after_tax + tip_amount

# Round to two decimal places
final_bill = final_bill.quantize(
    Decimal("0.01"),
    rounding=ROUND_HALF_UP
)

print("Original bill:", bill)
print("Sales tax:", tax_amount)
print("Bill after tax:", bill_after_tax)
print("Tip:", tip_amount)
print("Final bill:", final_bill)