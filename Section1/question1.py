### Q1. Create a class Employee with: (3 Marks)
# • Private variable __salary = 50000
# • Method increment() fi salary += 10000
# • Method deduct() fi salary -= 5000
# • Method get_salary() fi print salary
# Create 2 objects and call all methods on both.

class Employee:
    __salary = 50000
    
    def increment(self):
        self.__salary += 10000
        print("Salary Incremented")
    
    def deduct(self):
        self.__salary -= 5000
        print("Salary Deducted")
    
    def get_salary(self):
    
        print("Your current Salary is : ",self.__salary)
        

emp1 = Employee()
emp1.increment()
emp1.deduct()
emp1.get_salary()