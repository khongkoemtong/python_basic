
import numpy

file = numpy.genfromtxt('testing.csv',dtype=None,delimiter=',', names=True, encoding='utf-8')



for  result in file :
    if result['gender'] =="Female":
        print(f"""
            Name : {result['name']}
            Age : {result['age']}
            Gender : {result['gender']}
            Salary : {result['salary']}
""")
        