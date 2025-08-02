#Classify a person's age group: Child(< 13), Teenager(13-19), Adult(20-59), Senior(60+)
age = int(input("Enter person's age: "))
if age < 13:
    print("The person is a child.")
elif 13 <= age <=19:
    print("The person is a Teenager.")
elif 20 <= age <=59:
    print("The person is a Adult.")
else:
    print("The person is a Senior.")
print("Person classification done for today.")


def person(age):
    if age < 13:
        print("The person is a child.")
    elif 13 <= age <=19:
        print("The person is a Teenager.")
    elif 20 <= age <=59:
        print("The person is a Adult.")
    else:
        print("The person is a Senior.")
    print("Person classification done for today.")

person(int(input("Enter person's age: ")))
print("Thank you for your help.")

