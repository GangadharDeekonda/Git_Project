'''3class Car:
    company="BMW"
    model='2026'
ob1=Car()
ob2=Car()
ob3=Car()
print(ob1.company)
print(ob2.company)
print(ob3.company)
'''
'''4
class Mobile:
    name='gangadhar'
ob1=Mobile()
print(type(ob1))
'''
'''5
class Laptop:
    brand='hp'
    brand1='Dell'
ob1=Laptop()
ob2=Laptop()
print(type(ob1))
print(type(ob2))
'''
'''6
class Book:
    book1='india'
    book2='japan'
ob1=Book()
ob2=Book()
ob3=Book()
ob4=Book()
ob5=Book()
print(ob1.book1)
'''
'''7
class Person:
    name='gangadahar'
ob1=Person()
print(Person.name)
'''
'''8
class Animal:
    bird='sapproe'
    animal1='cow'
ob1=Animal()
ob2=Animal()
print(type(ob1),type(ob2))
'''
'''9
class College:
    branch='ece'
ob1=College()
ob2=College()
ob3=College()
print(type(ob1),type(ob2),type(ob3))
'''
'''10
class BankAccount:
    name='gangadhar'
    acno=12334
    mobile=997757
ob1=BankAccount()
ob2=BankAccount()
print(BankAccount.name,BankAccount.acno,BankAccount.mobile)
'''
'''11

class Student:
    pass
ob1=Student()
ob1.name=input('Enter name:')
ob1.age=int(input('Enter age:'))
ob1.marks=int(input('Enter marks:'))            
print(ob1.name,ob1.age,ob1.marks)
'''
'''12
class Employee:
    pass
ob1=Employee()
ob1.emp_id=input('enter id:')
ob1.name=input('enter name:')
ob1.salary=int(input('enter salary:'))
ob1.department=input('enter department:')
print(ob1.emp_id)
'''
'''13
class Car:
    pass
ob1=Car()
ob1.brand=input('enter brand:')
ob1.model=input('enter model:')
ob1.color=input('enter color:')
ob1.price=int(input('enter price:'))
print(ob1.brand)
print(ob1.model)
print(ob1.color)
print(ob1.price)              
'''
'''14
class Mobile:
    pass
ob1=Mobile()
ob1.brand=input('enter mobile brand:')
ob1.model=input('enter model:')
ob1.RAM=input('enter RAM:')
ob1.price=int(input('enter price:'))
print(ob1.brand,ob1.model,ob1.RAM,ob1.price)              
'''
'''15
class Laptop:
    pass
ob1=Laptop()
ob1.company=input('enter comapny:')
ob1.processor=input('enter processor:')
ob1.RAM=input('enter RAM:')
ob1.storage=input('enter storage:')
print(ob1.company,ob1.processor,ob1.RAM,ob1.storage)

'''
'''16
class Book:
    pass
ob1=Book()
ob1.title=input('enter title:')
ob1.author=input('enter author:')
ob1.price=int(input('enter price:'))
ob1.number_of_pages=int(input('enter number_of_pages:'))
print(ob1.title)
print(ob1.author)
print(ob1.price)
print(ob1.number_of_pages)              
 '''
'''17
class Person:
    def __init__(bob,name,age,city,occupation):
        bob.name=name
        bob.age=age
        bob.city=city
        bob.occupation=occupation
details=Person(input('enter Name:'),int(input('enter age:')),input('enter city:'),input('enter occupation:'))
print(details.city)
'''
'''18
class Product:
    def __init__(bob,pid,name,price,quantity):
        bob.pid=pid
        bob.name=name
        bob.price=price
        bob.quantity=quantity
ob1=Product(int(input('enter id:')),input('enter name:'),int(input('enter price:')),int(input('enter quantity:')))        
print(ob1.pid)        
'''
'''19
class Movie:
    def __init__(bob,mname,director,language,rating):
        bob.mname=mname
        bob.director=director
        bob.language=language
        bob.rating=rating
ob1=Movie(input('enter mname:'),input('enter director:'),input('enter language:'),int(input('enter rating:')))        
print(ob1.mname)
'''
'''20
class College:
    def __init__(bob,cname,location,course,nof_students):
        bob.cname=cname
        bob.location=location
        bob.course=course
        bob.nof_students=nof_students
obj=College(input('enter college name:'),input('enter location:'),input('enter course:'),int(input('enter number of students:')))
print(obj.course)
'''
'''
#***Create  a class called FourWheeler, where it has 3 generic properties and a constructor which has 2 specific properties.
#Create all the methods like display, update and create atleast 2 static method for a given class.

class AudieCar:
    name='Audie'
    model='2026'
    color='Blue'
    def __init__(self):
        self.mileage=input('enter mileage:')
        self.oil_capcity=int(input('enter oil_capcity:'))
    def display(self):
        print(f'your car name is {self.name} ,car color is {self.color},and car model is {self.model}') 
    def update(self,new):
        self.color=new
    @staticmethod
    def structure():
        print("world number one car")
        print("happy to drive")
byer=AudieCar()
byer.display()
byer.structure()
byer.update(input('enter a new color:'))
byer.display()
byer.structure()
***'''
'''21
class Student:
    def __init__(self,name,age,marks):
        self.name=name
        self.age=age
        self.marks=marks
ob1=Student('Vikram',23,89)
ob2=Student('Gangadhar',24,90)
print(ob1.name,ob1.age,ob1.marks)
print(ob2.name,ob2.age,ob2.marks)
 '''
'''#22
class Employee:
    def __init__(self,emp_id,name,salary):
        self.emp_id=emp_id
        self.name=name
        self.salary=salary
ob1=Employee(101,'gangadhar',30000)
ob2=Employee(102,'ram',40000)
ob3=Employee(103,'viram',50000)
print(ob1.name,ob1.emp_id,ob1.salary)
print(ob2.name,ob2.emp_id,ob2.salary)
print(ob3.name,ob3.emp_id,ob3.salary)
'''
'''23
class Car:
    def __init__(self,brands,color,prices):
        self.brands=brands
        self.color=color
        self.prices=prices
ob1=Car(input('enter brand :'),input('enter color:'),int(input('enter price:')))
ob2=Car('BMw','Red',2000000)
ob3=Car('hydai','Blue',2300000)
print(ob1.brands,ob1.color,ob1.prices)
print(ob2.brands,ob2.color,ob2.prices)
print(ob3.brands,ob3.color,ob3.prices)

'''
'''24
class Mobile:
    def __init__(self,brand,model,price):
        self.brand=brand
        self.model=model
        self.price=price
ob=Mobile(input('enter brand:'),input('enter model:'),input('enter price:'))
ob2=Mobile('apple','17pro',270000 )
print(ob.brand,ob.model,ob.price)
print(ob2.brand,ob2.model,ob2.price)
'''
'''25
class Product:
    def __init__(self,name,price,quantity):
        self.name=name
        self.price=price
        self.quantity=quantity
ob1=Product('food',499,2)
ob2=Product('food',399,2)
ob3=Product('food',299,1)
print(ob1.name,ob1.price,ob1.quantity)
print(ob2.name,ob2.price,ob2.quantity)
print(ob3.name,ob3.price,ob3.quantity)

'''
'''26

class Book:
    def __init__(self):
        self.title=input('enter title:')
        self.author=input('enter author:')

ob1=Book()
ob2=Book()
ob3=Book()
ob4=Book()
print(ob1.title,ob1.author)
'''
'''27
class Person:
    def __init__(self):
        self.name=input('enter name:')
        self.age=int(input('enter age:'))
        self.city=input('enter city:')
ob1=Person()
ob2=Person()
print(ob1.name,ob1.age,ob1.city)
 '''
'''28
class Laptop:
    def __init__(hyd):
        hyd.company=input('enter laptop company name:')
        hyd.ram=input('enter ram:')
        hyd.price=int(input('enter price:'))
ob1=Laptop()        
ob2=Laptop()
print(ob1.company,ob1.ram,ob1.price)                     
'''
'''29
class BankAccount:
    def __init__(self):
        self.name=input('enter your name:')
        self.acno=int(input('enter your acno:'))
        self.mobile=int(input('enter your mobile number:'))
ob1=BankAccount()
ob2=BankAccount()
print(ob1.name,ob1.acno,ob1.mobile)                       
      
'''
'''30
class Movie:
    def __init__(self):
        self.name=input('enter movie name:')
        self.language=input('enter your language:')
        self.ratings=int(input('enter rating:'))
ob1=Movie()
ob2=Movie()
ob3=Movie()
print(ob1.name,ob1.language,ob1.ratings)
'''
'''31
class Student:
    name='gangadhar'
    marks=85
    @classmethod
    def update(cls,new):
        cls.marks=new
ob1=Student()
print(ob1.name)
print(ob1.marks) 
ob1.update(int(input('enter new marks:')))
print(ob1.name)
print(ob1.marks)              
'''
'''32
class Employee:
    name='gangadhar'
    salary=50000
    def update(self,new):
        self.salary=new
ob1=Employee()
print(ob1.name)
print(ob1.salary)
ob1.update(int(input('enter updated salary:')))
print(ob1.name)
print(ob1.salary)           
'''
'''33
class Car:
    brand="BMW"
    color="BLUE"
    def modify(self,new):
        self.color=new
        print(f'your car is {self.brand} and color is {self.color}')
ob1=Car()        
print(ob1.brand)
print(ob1.color)
ob1.modify(input('enter color:'))
print(ob1.brand)
print(ob1.color)                
'''
'''34
class Mobile:
    brand=input('enter mobile brand:')
    price=int(input('enter price:'))
    def update(self,new):
        self.price=new
ob=Mobile()
print(ob.brand)
print(ob.price)
ob.update(int(input('enter new price:')))
print(ob.brand)
print(ob.price)
'''
'''35
class Product:
    name=input('enter name:')
    price=499
    quantity=2
    def update(self,new):
        self.quantity=new
ob=Product()
print(ob.name)
print(ob.price)
print(ob.quantity)
ob.update(int(input('enter new  quantity:')))
print(ob.name)
print(ob.price)
print(ob.quantity)
'''
'''36
class Person:
    name='Gangadhar'
    city='Piduguralla'
    def update(self,new):
        self.city=new
ob=Person()
print(ob.name)
print(ob.city)
ob.update(input('Enter new city:'))
print(ob.name)
print(ob.city)
'''
'''37
class Laptop:
    Ram=input('enter Ram:')
    storage=input('enter storage :')
    def modify(self,new):
        self.Ram=new
ob=Laptop()
print(ob.Ram,ob.storage)
ob.modify(input('enter new ram:'))
print(ob.Ram,ob.storage)
'''
'''38
class Book:
    title=input('enter title of book:')
    price=int(input('enter price:'))
    def ch_name(self,new,new1):
        self.title=new
        self.price=new1
ob=Book()
print(ob.title,ob.price)
ob.ch_name(input('enter new title:'),int(input('enter new price:')))
print(ob.title,ob.price)
'''
'''39
class Student:
    marks=60
    
ob1=Student()
print(ob1.marks)
ob1.marks=90
ob2=Student()
print(ob1.marks)
print(ob2.marks)

'''
'''40
class Employee:
    dep='Ptyhon'
ob=Employee()
bob=Employee()
print(ob.dep)
print(bob.dep)
ob.dep='Java'
print(ob.dep)
print(bob.dep)
'''
'''41
class Student:
    name='gangadhar'
    s_id=117
    course='python'
ob=Student()
print(dir(ob))

'''
'''42
class Employee:
    emp_name='Ganagadhar'
    emp_id=117
ob=Employee()
print(dir(Employee))
'''
'''43
class Car:
    brand='nike'
    color='white'
ob=Car()
print(Car. __dict__)

'''

'''constructor
class SBI:
    amount=1000
    def __init__(self):
        self.name=input('enter your name:')
        self.balance=1000
    def display1(self):
        print(f'your account balance is {self.balance}')
class HDFC:
    am=5000
    def __init__(self):
        self.name1=input('enter your bank name:')
        self.balance1=5000
    def display2(self):
        print(f'your HDFC account balnace is {self.balance1}')
class UPI(SBI, HDFC):
    def __init__(self):
        
        SBI.__init__(self)
        HDFC.__init__(self)
        self.total=self.balance + self.balance1
    def display3(self):
        super().display1()
        super().display2()
        print(f'your total balance {self.total}')
ob=UPI()
ob.display3()
'''

'''44
class Student:
    name=input('Enter your NAme:')
    age=int(input('enter your age:'))
    marks=int(input('ENter your marks:'))
    
ob=Student()
ob.marks=98
print(ob.marks)
print(f'your upadted marks are{ob.marks}')
'''
'''45

class Employee:
    def __init__(self, emp_id, emp_name):
        self.emp_id = emp_id
        self.emp_name = emp_name
ob1 = Employee(101, 'Vikram')
ob2 = Employee(102, 'Ram')
print(ob1.__dict__)
print(ob2.__dict__)
'''
'''46

class Mobile:
    brand=input("Enter mobile brand:")
    ram=int(input("Enter mobile ram:"))
ob=Mobile()
print(ob.brand,ob.ram)
print(type(ob.brand),type(ob.ram))
'''
'''47

class Book:
    def __init__(self):
        self.title=input("enter book title:")
        self.author=input("Enter book author:")
ob=Book()
print(ob.__dict__)
'''
'''48

class Person:
    name=input('Enter your name:')
    loc=input("Enter your Location:")
    course=input('enter your course:')
ob=Person()
ob.course='python full stack'
print(dir(ob))
print(ob.__dict__)
'''
'''49

class Student:
    name=input('enter your name:')
    age=int(input('enter your age:'))
ob1=Student()

ob1.name = 'Rahul'
ob1.age = 20
ob1.course = 'Python Full Stack'
print(ob1.__dict__.keys())
'''
'''50
class Employee:
    pass
ob=Employee()
ob.name=input('enter your name:')
ob.age=int(input('enter your age:'))
ob.loc=input('enter your location:')
print(ob.__dict__.values())
'''
'''51

class Student:
    college_name=input("enetr college name:")
    college_loc=input("enter location:")
ob1=Student()
ob2=Student()
print(ob1.college_name)
print(ob2.college_name)
'''
'''52

class Employee:
    company_name=input('Enter your company_name : ')
ob1=Employee()
ob2=Employee()
ob3=Employee()
print(ob1.company_name)
print(ob2.company_name)
print(ob3.company_name)
'''
'''53
class Car:
    fuel_type=input('enter fuel_type:')
ob1=Car()
ob2=Car()
ob3=Car()
print(ob1.fuel_type)
print(ob2.fuel_type)
print(ob3.fuel_type)

'''
'''54
class Student:
    college_name=input('enter college name:')
ob1=Student()
ob1.college_loc=input('enter your location:')
print(ob1.college_name, ob1.college_loc)
 '''
'''55
class Employee:
    company_name=input('enter company name:')
ob=Employee()
ob.salary=int(input('enter your salary:'))
print(ob.company_name)
print(ob.salary)              
'''
'''56

class Laptop:
    operating_system=input('enter Laptop name:')
ob1=Laptop()
ob2=Laptop()
ob1.ram=input('enter ram:')
ob2.ram=input('enter ram:')
print(ob1.operating_system ,ob1.ram)
print(ob2.operating_system ,ob2.ram)
'''

'''57

class College:
    university_name=input('Enter University name:')
ob1=College()
ob2=College()
ob3=College()
ob1.course=input('enter your course:')
ob2.course=input('enter your course:')
ob3.course=input('enter your course:')
print(ob1.university_name, ob1.course)    
print(ob2.university_name, ob2.course)    
print(ob3.university_name, ob3.course)    
'''
'''58

class Product:
    tax_percentage=float(input('Enter tax percentage:'))
ob1=Product()
ob2=Product()
ob1.price=(25000)
ob2.price=(499)
print(ob1.tax_percentage, ob1.price)                         
print(ob2.tax_percentage, ob2.price)
'''
'''59
class Student:
    course_name=input('enter course name:')
ob1=Student()
ob2=Student()
print(ob1.course_name)
print(ob2.course_name)
Student.course_name=input('enter changed course:')
ob1=Student()
ob2=Student()
print(ob1.course_name)
print(ob2.course_name)
'''
'''60

class Employee:
    company_name=input('Enter your company name:')
ob1=Employee()
ob2=Employee()
ob1.company_name='gangadhar pvt limited'
print(Employee.company_name)
print(ob1.company_name)
print(ob2.company_name)

'''
'''class Passport:
    def __init__(self):
        self.application=input("enter your application name: ")
        self.country=input("enter your country: ")
        self.state=input("enter your state: ")
        self.district=input("enter your district: ")
        self.mandal=input("enter your manda: ")
        self.city=input("enter your city: ")
     
ob=Passport()

if ob.country=="india":
    if ob.state=="andhra pradesh":
        if ob.district=="palanadu":
            if ob.mandal=="piduguralla":
                if ob.city=="piduguralla":
                    print("Passport Verification Successful")
                else:
                    print("Invalid city")    
            else:
                print("Invalid mandal")    
        else:
            print("Invalid district")

    else:
        print("Invalid state")    
else:
    print("Invalid country") '''

      



    



































        
    

    
        
        
















      
