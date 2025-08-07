#Check if password is "Week", "Medium", or "Strong".
#Criteria < 6 chars (Weak), 6-10 chars (Medium), >10 chars (Strong)

def pwd(char):
    if char < 6:
        pwd = "weak"
    elif char < 10:
        pwd = "Medium"
    else:
        pwd = "Strong"

pwd(6)
pwd(7)


