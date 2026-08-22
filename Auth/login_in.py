def login ():
    while True:
            print(" ======= Login in =======")
            name = input(" Enter user name : ")

            if name == "alan":
                password = input(" Enter user password : ")
                if password == "67":
                    print(" Loged in !")
                    return True
                else:
                    print(" Wrong password")
                    return False
            else:
                print(" Wrong user name ")
                return False              
        

    