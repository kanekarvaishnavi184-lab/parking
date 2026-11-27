vehicle = input("Enter vehicle type (Two-wheeler/Four-wheeler/Heavy): ").lower()
hours = int(input("Enter parking hours: "))
number = input("Enter vehicle number: ")

if vehicle == "two-wheeler":
    fee = hours * 20
elif vehicle == "four-wheeler":
    fee = hours * 50
elif vehicle == "heavy":
    fee = hours * 100
else:
    fee = 0
    print("Invalid vehicle type")

print("Vehicle Number:", number)
print("Vehicle Type:", vehicle)
print("Parking Hours:", hours)
print("Parking Fee: Rs.", fee)