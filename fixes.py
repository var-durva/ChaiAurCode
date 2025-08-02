#Assign a letter grade based on a student's score:
#A (90-100), B (80-89), C(70-79), D(60-69), F(below 60)

def student(score):
    if score >= 100:
        print("Please check your score again.")
        exit()  # if score greater than 100 than exit.
    elif 90 < score < 100:
        print("Student grade is A")
    elif 80 < score < 89:
        print("Student grade is B")
    elif 70 < score < 79:
        print("Student grade is C")
    elif 60 < score < 69:
        print("Student grade is D")
    else:
        print("Student grade is F")
    print("Done with grading system.")

student(int(input("Enter student score: ")))