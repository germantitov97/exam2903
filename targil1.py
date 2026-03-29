'''write a program the inputs grades from the user until the user enters -999'''
def grade_input():
    valid_grades = []
    while True:
        try:
            grade = int(input("Enter your grades: "))
            if grade == -999:
                if len(valid_grades) < 10:
                    print("need at least 10 valid grades. keep entering")
                    continue
                break
            if grade < 0 or grade > 100:
                print("Please enter a valid grade (0-100)")
                continue
            else:
                valid_grades.append(grade)

        except ValueError:
            print("Error not a number")
            continue
    print("Class average valid grades:",sum(valid_grades)/len(valid_grades))
    print("Highest valid grades:", max(valid_grades))
    print("Number of valid grades:",len(valid_grades))
    print("valid grades list:",valid_grades) # just for checking



grade_input()


