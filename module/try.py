try:
    with open('testing.txt','r') as file :
         text = file.read()
    print(text)    



except NameError as err :
     print(err)     

except FileNotFoundError as e:
     print("ot see file te  ",e)



     