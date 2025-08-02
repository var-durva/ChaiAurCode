#Determine if a fruit is ripe, overripe, or unripe based on its color.
#Banana: Green - Unripe, Yellow - Ripe, Brown - Overripe

fruit = input("Enter fruit Name: ")

if fruit == "Banana":
    fruit_color = input("Enter fruit color: ")
    if fruit_color == "Green":
        print("Fruit is unripe.")
    elif fruit_color == "Yellow":
        print("Fruit is ripe.")
    elif fruit_color == "Brown":
        print("Fruit is overripe.")
    elif fruit_color == "White":
        print("Fruit is overripe.")

else:
    print("Fruit is good to eat.")
