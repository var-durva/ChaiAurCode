#Suggest an activity based on the weather
#Sunny - Go for a walk, Rainy - Read a book, Snowy - Build a snowman.

weather = input("Enter weather of your area: ")

if weather == "Sunny":
    activity = "Go for a walk."
elif weather == "Rainy":
    activity = "Lets read a book."
elif weather == "Snowy":
    activity = "Lets build a snowman."
else:
    activity = "I haven't check weather."
print(activity)
