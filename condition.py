username = str(input("Enter Username :"))

if  username=="jonh":
    email = str(input("Enter Email : "))
    if email=="jonh@gmail.com":
        passw = str(input("Enter Password : "))
        if passw=="123":
            print("contragulation  Login success !")
        else:
            print("wrong Password try again !")
    else:
        print("wrong Email please Try again !")
else:
    print("Wrong username please Try again !")
            