A=0
B=0
def Vote ():
    global A,B
    while True:

        print("""
        A.vote to A 
        B.vote to B
        Q.Exit
""")    
        option= str(input("Enter option : "))
        if option=="A" or  option=="a":
            A+=1
            print (f"sum(A) = {A}")
        elif option=="B" or option=="b":
            B+=1
            print (f"sum(B) = {B}")
        elif option=="Q" or option =="q":
            if A>B:
                print("A Win")
            elif B>A:
                print("B win")
            else:
                print("equel each other ")        
            break
        else:
            print("Invalid option please try again !")        
Vote()    