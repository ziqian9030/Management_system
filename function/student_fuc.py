def add_student():
    stu_id = int(input(" Enter student Id : "))
    stu_name = input(" Enter student name : ")
    stu_grade = int(input(" Enter student grade : "))

    file = open("student.txt", "a")
    file.write(f" Student ID : {stu_id}\n")
    file.write(f" Student name : {stu_name}\n")
    file.write(f" Student grade : {stu_grade}\n")
    file.close()

def show_student():
    file = open("student.txt", "r")
    data = file.read()
    print(data)
    file.close()


def search_student():
    file = open("student.txt", "r")
    data = file.read()
    st_search = input(" Enter student Id to search : ")
    if st_search in data:
        print(" Student has been found !")
    else:
        print(" No students has been found ")
    file.close()

def update_student():
    student = input(" Enter student name : ")
    file = open("student.txt", "r")
    lines = file.readlines()
    file.close()

    found = False
    i = 1
    while i < len(lines):
        line = lines[i]
        if student in line:
            found = True
            new_id = int(input("Enter new ID : "))
            new_name = input(" Enter new name : ")
            new_grade = int(input(" Enter new grade : "))
            lines[i-1] = f"ID:{new_id}\n"
            lines[i] = f"Name :{new_name}\n"
            lines[i+1] = f"Grade :{new_grade}\n"
            break
        i = i + 3
    if found == True:
        file = open("student.txt", "w")
        file.writelines(lines)
        file.close()
        print(" Student has updated ")
        # break
    else:
        print(" student not found ")

def delete_student():
    file = open("student.txt","r")
    del_student = input(" Enter the student name to delete : ")
    lines = file.readlines()
    file.close()
    found = False
    new_lines = []
    i = 1
    while i < len(lines):
        line = lines[i]
        if del_student in line:
            found = True
        else:
            new_lines.append(lines[i])
            new_lines.append(lines[i-1])
            new_lines.append(lines[i+1])
        i = i+3
    if found == True:
        file = open("student.txt","w")
        file.writelines(new_lines)
        file.close()
        print(" Student has been delete")
    else:
        print(" no student has been found ")