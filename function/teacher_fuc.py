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