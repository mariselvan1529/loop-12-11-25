units = int(input("Enter units consumed: "))

if units <= 100:
    bill = units * 1.5
elif units <= 200:
    bill = (100 * 1.5) + (units - 100) * 2.5
elif units <= 300:
    bill = (100 * 1.5) + (100 * 2.5) + (units - 200) * 4.0
else:
    bill = (100 * 1.5) + (100 * 2.5) + (100 * 4.0) + (units - 300) * 5.0

# Apply surcharge
if bill > 1000:
    bill += bill * 0.1

print("Total Bill: ₹",bill)
