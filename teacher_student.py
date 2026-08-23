import function.teacher_fuc as teacher_fuc
import function.student_fuc as student_fuc
import Auth.login_in as login 
if login.login():
    while True:
        print(" ===== Menu =====")
        print(" 1. Teacher management")
        print(" 2. Student management")
        print(" 3. Exist ")
        choice = int(input(" Enter your choice : "))
        match choice:
            case 1:
                print(" ===== Teacher management =====")
                print(" 1. Add teacher ")
                print(" 2. Show teacher ")
                print(" 3. Search teacher ")
                print(" 4. Update teacher")
                print(" 5. Delete teacher")
                sub_choice = int(input(" Enter your choice : "))
                match sub_choice:
                    case 1:
                        teacher_fuc.add_teacher()
                    case 2:
                        teacher_fuc.show_teacher()
                    case 3:
                        teacher_fuc.search_teacher()
                    case 4:
                        teacher_fuc.update_teacher()
                    case 5:
                        teacher_fuc.delete_teacher()
            case 2:
                print(" ===== student management =====")
                print(" 1. Add student ")
                print(" 2. Show student ")
                print(" 3. Search student ")
                print(" 4. upadate student ")
                print(" 5. Delete student ")

                sub2_choice = int(input(" Enter your choice : "))
                match sub2_choice:
                    case 1: 
                        student_fuc.add_student()
                    case 2:
                        student_fuc.show_student()
                    case 3:
                        student_fuc.search_student()
                    case 4:
                        student_fuc.update_student()
                    case 5:
                        student_fuc.delete_student()

            case 3:
                print(" Thank you for using ")
                break
else:
    print(" falied to login in")