students = []
grades = []

def display_student():
    name = input("display student: ")

def search_student():
    name = input("name: ")

def remove_student():
    name = input("name: ")
    del students[name]



def get_grades(grade):

    if grade >= 90 :
        return("A")
    elif grade >= 80 :
        return("B")
    elif grade >= 60 :
        return("c")
    else : 
        return("F")

while True:
    choose = input("choose option: 1.add student "
    "2.statistics 3.search student 4.remove student 5.exit: ")

    if choose == "1":


     name = input("enter name :")
     number = input("enter your grade :")
     grade = get_grades(int(number))
    
     students.append([name, "-", grade])
     grades.append(int(number))

     print(f"your name id {name}")
     print(f"Your grade is: {grade}")


    if choose == "2":

       min_grade = min(grades)
       max_grade = max(grades)
       avg_grade = sum(grades) / len(grades)

       print(f"minimum grade: {min_grade}")
       print(f"maximam grade: {max_grade}")
       print(f"avarage grade: {avg_grade}")

    if choose == "3":
        name = input("enter name to search: ")
        found = False
        for student in students:
            if student[0] == name:
                print(f"Student found: {student[0]} - {student[2]}")
                found = True
                break
        if not found:
            print("Student not found.")


    if choose == "4":
        name = input("enter name to remove: ")
        found = False
        for student in students:
            if student[0] == name:
                students.remove(student)
                print(f"Student {name} removed.")
                found = True
                break
        if not found:
            print("Student not found.")


    if choose == "5":
        print("Exiting the program.")
        break
    











