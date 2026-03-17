

while True:
    print("="*50)
    print(" "*20+"Input data")
    print("="*50)
    code = str(input("Enter code  :"))
    name = str(input("Enter Name : "))
    qty =int (input("Enter qty :"))
    price = float(input("Enter price : "))

    total = qty * price
    payment =0

    if (total >0  and total <=10):
        payment = total - (total*10)/100
    elif (total >=10 and total<=20):
        payment = total-(total*20)/100  



    


    print("="*50)
    print(" "*20+" Result ")
    print("="*50)

    print(f"""
      Total : {total}
      Payment :{payment}  


""")
          
    option = input("do you want to continues (yes/no) ?")
    if (option =="no"):
        break







