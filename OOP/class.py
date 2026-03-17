student_arr = []

class Student :
    def __init__(self):
        self.id =0
        self.name =""
        self.age=0
        self.gender =""
        self.grade = ""

    def Input (self):
        self.id = int (input("Enter id : "))
        self.name = input("Enter name : ") 
        self.age = int(input("Enter age : "))
        self.gender = input("Enter gender : ")
        self.grade = input("Enter grade  : ")  
        student_arr.append(self)

    def Output (self):
        for myobj in student_arr :
            print(f"""
                ID : {myobj.id}
                Name : {myobj.name}
                Age : {myobj.age}
                Gender : {myobj.gender}
                Grade : {myobj.grade}

""")
    
    def  Update (self):  
         update_data = str(input("Enter (id /name ) to update :  : "))
         if update_data.isdigit(): 
             for mydata in student_arr :
                 myid = int(update_data)
                 if mydata.id == myid :
                     mydata.id = int (input("Enter new id : "))
                     mydata.name = input("Enter new name : ")
                     mydata.age = int(input ("Enter nnew age : "))
         else :
             for mydata in student_arr :
                 if mydata.name == update_data :
                     mydata.id = int (input("Enter new id : "))
                     mydata.name = input("Enter new name : ")
                     mydata.age = int(input ("Enter nnew age : "))
                     

    def Delete (self):
        update_data = str(input("Enter (id /name ) to update :  : "))
        if update_data.isdigit(): 
            for mydata in student_arr :
               myid = int(update_data)
               if mydata.id == myid :
                    student_arr.remove(mydata)
        else :
            for mydata in student_arr :
                if mydata.name == update_data :
                    student_arr.remove(mydata)

                             
while True:
    print("""
            1.CREATE
            2.READ
            3.UPDATE
            4.SEARCH
            5.DELETE
            6.EXIT


""")
    
    option = int(input("Enter option : "))
    stu = Student()

    if option ==1 :
        print("="*50)
        print(" "*20,"CREATE")
        print("="*50)
        stu.Input()


    elif option ==2 :
        print("="*50)
        print(" "*20,"READ")
        print("="*50)
        stu.Output()

    elif option ==3 :
        print("="*50)
        print(" "*20,"UPDATE")
        print("="*50)
        stu.Update()    
    elif option ==5 :
        print("="*50)
        print(" "*20,"DELETE")
        print("="*50)
        stu.Delete()

