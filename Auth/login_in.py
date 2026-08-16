def login ():
    while True:
            print(" ======= Login in =======")
            name = input(" Enter user name : ")

            if name == "alan":
                password = input(" Enter user password : ")
                if password == "67":
                    print(" Loged in !")
                    break
                else:
                    print(" Wrong password")
                    break
            else:
                print(" Wrong user name ")
                return False
                
        

    