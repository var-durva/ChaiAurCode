#Choose a mode of transportation based on tne distance
#Walk <3, 3-15 km Bike, >15km car

distance = int(input("Kindly enter distance: "))

if distance < 3:
    modeOfTransportation = "Walk"
elif distance <= 15:
    modeOfTransportation = "Bike"
else:
    modeOfTransportation = "Car"

print("Lets go with", modeOfTransportation)


