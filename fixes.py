#Assign a letter grade based on a student's score:
#A (90-100), B (80-89), C(70-79), D(60-69), F(below 60)

def student(score):
    if score >= 100:
        print("Please check your score again.")
        exit()  # if score greater than 100 than exit.
    elif 90 < score < 100:
       grade = "A"
    elif 80 < score < 89:
        grade = "B"
    elif 70 < score < 79:
        grade = "C"
    elif 60 < score < 69:
        grade = "D"
    else:
        grade = "F"
    print(f"Student {score} score, so grade {grade}")

student(int(input("Enter student score: ")))

def sum(a, b):
    sum = a+b
    print(sum)

sum(1,2)
sum(2, 89)
sum(333, -567)

sum(23, 78)

def multi(b, c):
    multi = b*c
    print(multi)

multi(10, 70)
multi(2322, 767098)

