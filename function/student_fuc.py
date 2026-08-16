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
        