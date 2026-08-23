def add_teacher():
    t_id = int(input(" Enter teacher ID : "))
    t_name = input(" Enter teacher name : ")
    t_age = input(" Enter teacher age : ")
    t_exp = int(input(" Enter teacher's experience in year : "))
    t_subj = input(" Enter teacher's subject : ")

    file = open("teacher.txt","a")

    file.write(f"Teacher ID : {t_id} \n")
    file.write(f"Teacher name : {t_name} \n")
    file.write(f"Teacher age : {t_age} \n")
    file.write(f"Teacher experience : {t_exp} \n")
    file.write(f"Teacher teaching subject : {t_subj} \n")

    file.close()

def show_teacher():
    file = open("teacher.txt", "r")
    data = file.read()
    print(data)
    file.close()

def search_teacher():
    file = open("teacher.txt", "r")
    data = file.read()
    t_search = input(" Enter teacher ID to search : ")
    if t_search in data:
        print(" Teacher found !")
    else:
        print(" no teacher has been found ")
    file.close()

def update_teacher():
    teacher = input(" Enter teacher name : ")
    file = open("teacher.txt", "r")
    lines = file.readlines()
    file.close()

    found = False

    i = 1
    while i < len(lines):
        line =lines[i]
        if teacher in line:
            found = True
            new_id = int(input(" Enter new ID : "))
            new_name = input(" Enter new name : ")
            new_age = int(input(" Enter new age : "))
            new_exp = int(input("Enter new experience in teaching : "))
            new_subject = input(" Enter new teaching subject ")

            lines[i-1] = f" Teacher ID = {new_id}"
            lines[i] = f" Teacher name = {new_name}"
            lines[i+1] = f" Teacher age = {new_age}"
            lines[i+2] = f" Teacher experience = {new_exp}"
            lines[i+3] = f" Teacher subject = {new_subject}"
            break
        i = i + 5
    if found == True:
        file = open("teacher.txt","w")
        file.writelines(lines)
        file.close()
        print("Teacher has been upadated !")
    else:
        print("no teacher has been found !")

def delete_teacher():
    del_teacher = input(" Enter teacher name to delete : ")
    file = open("teacher.txt","r")
    lines = file.readlines()
    file.close()
    i = 1
    new_lines =[]
    found = False

    while i < len(lines):
        line = lines[i]
        if del_teacher in line:
            found = True
        else:
            new_lines.append(lines[i-1])
            new_lines.append(lines[i])
            new_lines.append(lines[i+1])
            new_lines.append(lines[i+2])
            new_lines.append(lines[i+3])
        i = i+5
    if found == True:
        file = open("teacher.txt","w")
        file.writelines(new_lines)
        file.close()
        print("The teacher has been deleted ")
    else:
        print(" No teacher has been found ")