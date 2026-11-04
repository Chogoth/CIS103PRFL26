
class Employee:
    
    num_of_emps=0
    raise_amount = 1.04
    
    def __init__(self,first,last,pay):
        self.first=first
        self.last=last
        self.pay=pay
        self.email=first + '.' + last + '@company.com'
        
        Employee.num_of_emps+=1
    
    def fullname(self):
        return '{} {} '.format(self.first, self.last)
    
    def apply_raise(self):
        self.pay=int(self.pay * self.raise_amount)
        
    @classmethod
    def set_raise_amount(cls,amount):
        cls.raise_amount=amount
        
    @classmethod
    def from_string(cls, emp_str):
        first,last,pay=emp_str.split('-')
        return cls(first, last, pay)
    
    @staticmethod
    def is_workday(day):
        if day.weekday()==5 or day.weekday()==6:
            return False
        return True
        
    
class Developer(Employee):
    raise_amount=1.10

    def __init__(self, first, last, pay, prog_lang):
        super().__init__ (first, last, pay)
        self.prog_lang = prog_lang
        
        
class Manager(Employee):
    def __init__(self, first, last, pay, employees=None):
        super().__init__ (first, last, pay)
        if employees is None:
            self.employees = []
        else:
            self.employees = employees
            
    def add_employee(self, employee):
        if employee not in self.employees:
            self.employees.append(employee)
    def remove_employee(self, employee):
        if employee in self.employees:
            self.employees.remove(employee)
            
    def print_employee(self):
        for employee in self.employees:
            print('---->', employee.fullname())
            
            
dev1=Developer('Correy', 'Schafer', 50000, 'Python')  
dev2=Developer('Ty', 'Some', 60000, 'C++')           
mgr1= Manager('Sue', 'Smith', 90000, [dev1])   
mgr1.add_employee(dev2)

mgr1.print_employee()

print(mgr1.email)      
            
            
            
print(issubclass(Manager, Employee))        
        
mgr1.add_employee(dev2)

mgr1.print_employee()

    
# emp_1=Employee('Corey', 'Schafer', 50000)
# emp_2=Employee('Test', 'User', 70000)

# emp_str_1='John-Doe-70000'
# emp_str_2='Steve-Smith-65000'
# emp_str_3='Bob-Doe-75000'


# import datetime
# my_date=datetime.date(2026,10,22)


# # print(Employee.is_workday(my_date))
# new_emp_1=Employee.from_string(emp_str_1)

# # print(new_emp_1.email)
# # print(new_emp_1.pay)
# # print(dev1.pay)
# # dev1.apply_raise()
# # print(dev1.pay)
# print(dev1.prog_lang)

# # emp_1.set_raise_amount(1.05)

# # print(Employee.num_of_emps)
# # print(Employee.raise_amount)
# # print(emp_1.raise_amount)
# # print(emp_2.raise_amount)

