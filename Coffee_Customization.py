#Customize a coffee order: 'small', 'medium' or 'large' with an option for 'extra shot' of espresso.

# coffee = input("Tell me size of coffee: ")
# size = input("Tell me the size of coffee you want: ")
#
# shot = "extra shot" if coffee == "espresso" else "Don't give the extra shot."
#
# print(coffee, size, "with", shot)


#----------------------------------------
def get_shot_recommendation(coffee_type):
    coffee_type = coffee_type.lower().strip()
    if coffee_type == "espresso":
        return "extra shot"
    elif coffee_type in ["latte", "cappuccino", "americano"]:
        return "normal shot"
    else:
        return "Don't give the extra shot."


def main():
    print("☕ Welcome to the Python Coffee Shop ☕")

    while True:
        coffee = input("\nTell me the type of coffee you want: ").strip()
        size = input("Tell me the size you want (small/medium/large): ").strip()

        shot = get_shot_recommendation(coffee)
        print(f"\nYour order: {size.title()} {coffee.title()} with {shot}.")

        more = input("\nWould you like to order another coffee? (yes/no): ").strip().lower()
        if more != "yes":
            print("Thank you for visiting. Have a great day! ☕")
            break


if __name__ == "__main__":
    main()


