from abc import ABC, abstractmethod
class Employee(ABC):

    def __init__(self,emp_id,name,base_salary):
        self.__emp_id=emp_id
        self.__name=name
        self.__base_salary=base_salary
    def get_emp_id(self):
        return self.__emp_id
    def get_name(self):
        return self.__name
    def get_base_salary(self):
        return self.__base_salary
    @abstractmethod
    def calculate_salary(self):
        pass
class FullTimeEmployee(Employee):
    def __init__(self,emp_id,name,base_salary,bonus):
        super().__init__(emp_id,name,base_salary)
        self.__bonus=bonus
    def calculate_salary(self):
        total_salary=self.get_base_salary()+self.__bonus
        return total_salary

class PartTimeEmployee(Employee):
    def __init__(self,emp_id,name,base_salary,hours_worked,rate_per_hour):
        super().__init__(emp_id,name,base_salary)
        self.__hours_worked=hours_worked
        self.__rate_per_hour=rate_per_hour

    def calculate_salary(self):
        total_salary= (self.__hours_worked) * (self.__rate_per_hour)
        return total_salary

class Manager:
    def __init__(self):
        self.employees=[]
    def add_employee(self,employee):
        self.employees.append(employee)
    def display(self):
        for employee in self.employees:
            print(f"{employee.get_emp_id()} and {employee.get_name()} and {employee.calculate_salary()}")
    def calculate_total_payroll(self):
        total=0
        for i in self.employees:
            total+=i.calculate_salary()
        return total

def main():
    manager=Manager()
    while True:
        print("1. Add Full-Time Employee\n2. Add Part-Time Employee\n"
                "3. Display Employees\n4. Calculate Total Payroll\n5. Exit")
        choice=int(input("enter the choice"))
        if choice==1:
            id=int(input())
            name=input()
            base_salary=int(input())
            bonus=int(input())
            manager.add_employee(FullTimeEmployee(id,name,base_salary,bonus))
        elif choice==2:
            id = int(input())
            name = input()
            base_salary = int(input())
            hours_worked = int(input())
            rate_per_hour=int(input())
            manager.add_employee(PartTimeEmployee(id,name,base_salary,hours_worked,rate_per_hour))
        elif choice==3:
            manager.display()
        elif choice==4:
            print(manager.calculate_total_payroll())
        elif choice==5:
            break
        else:
            print("Enter the correct choice")
if __name__=="__main__":
    main()









