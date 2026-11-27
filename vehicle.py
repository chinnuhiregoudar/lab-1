vehicle = input("Enter vehicle type:")
hours = int(input("Enter parking hours:"))
vehicle_no = input("Enter vehicle number:")

if vehicle == "Two":
    fee = hours * 20

elif vehicle == "Four":
    fee = hours * 50

elif vehicle == "heavy":
    fee = hours * 100

else:
    fee = 0
    print("Invalid vehicle type")

print("Vehicle:", vehicle)
print("Vehicle number:", vehicle_no)
print("Parking hours:", hours)
print("Parking fee:", fee)
