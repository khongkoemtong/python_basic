import data
import caculation

salary = data.salary
name = data.name

bonus = caculation.get_bonus(salary)
total = salary + bonus


print("Name :",name)
print("Salary : ",salary)
print("Bonus :",bonus)
print ("TOTAL Salary = ",total)

