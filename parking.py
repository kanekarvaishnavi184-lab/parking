vehicle = input("Enter vehicle type: ").lower()
hours = int(input("Enter number of hours: "))

if vehicle == "two-wheeler":
    fee = hours * 20
elif vehicle == "four-wheeler":
    fee = hours * 50
elif vehicle == "heavy":
    fee = hours * 100
else:
    fee = 0
    print("Invalid vehicle type")

print("Vehicle Type:", vehicle)
print("Parking Hours:", hours)
print("Parking Fee:", fee)