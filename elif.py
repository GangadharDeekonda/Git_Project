'''
num=int(input("enter a value:"))
if num>0:
    print("Positive")
elif num<0:
    print("Negative")    
else:
    print("Zero")    '''
'''
a=int(input())
if -9<=a<=9 :
    print("single-digit")
elif -99<=a<=99 :
    print("two-digit value")
elif -999<=a<=999 :
    print("three-digit value")
else:
    print("another value")    '''
'''
age=int(input("enter your age:"))
if age<13:
    print("Child")
elif age<18:
    print("Teenager")
elif age<60:
    print("Adult")
else:
    print("Senior Citizen")  '''

'''
student_marks=int(input("enter student marks:"))
if student_marks>=90 and student_marks<=100:
    print('A')
elif student_marks>=75 and student_marks<=89:
    print("B")
elif student_marks>=60 and student_marks<=74:
    print("C")
elif student_marks>=35 and student_marks<=59:
    print("D")
else:
    print("Fail !!!")'''    

'''
a=int(input('enter a number:'))
if a<0:
    print('Negative')

elif a%2==0:
    print("Positive even")
else:
    print("Positive odd")   '''

'''
month=int(input("enter month number:"))
if month==1:
    print("January")
elif month==2:
    print("February") 
elif month==3:
    print("March")       
elif month==4:
    print("April")
elif month==5:
    print("May")
elif month==6:
    print("June")     
elif month==7:
    print("July")
elif month==8:
    print("August")    
elif month==9:
    print("September")
elif month==10:
    print("October")
elif month==11:
    print("November")
elif month==12:
    print("December")
else:
    print("Invalid month")     '''

'''
day=int(input("Enter:"))
if day==1:
    print("Sunday")
elif day==2:
    print("Monday")
elif day==3:
    print("Tuesday")
elif day==4:
    print("Wednesday")
elif day==5:
    print("Thursday")
elif day==6:
    print("Friday")
elif day==7:
    print("Saturday")
else:
    print("Invalid")  '''

'''
p=input('ente:')
vowels="AEIOUaeiou"
if p in vowels:
    print("it is vowel")
elif "a"<=p<="z" or "A"<=p<="Z":
    print("Consonat")
elif "0"<=p<="9":
    print("digit")
else:
    print("specil character")  '''


'''
n=int(input("Enter:"))
if 1901<=n<2000:
    print("20th centyry")
elif 2001<=n<=2100:
    print("21st centuary")
else:
    print("Another centuary")    '''
'''
temperature=int(input("enter:"))
if 0<=temperature<=9:
    print("Cold")
elif 10<=temperature<=25:
    print("Warm")
else:
    print("Hot") '''   
    
'''                           
n=int(input())
m=int(input())
if n>m:
    print("n is greater than m")
elif n<m:
    print("m is greater n")

else:
    print("Both are equal") '''       

'''num1=int(input("num1:"))
num2=int(input("num2:")) 
num3=int(input("num3:"))
if num1>num2 and num1>num3:
    print("num1 is largest")
elif num2>num3 and num2>num3:
    print("num2 is largest")
elif num3>num1 and num3>num2:
    print("num3 is largest") 
else:
    print("both three are equal") '''  

'''
salary=int(input("enter:"))
if salary<20000:
    print("Low")
elif  20000<=salary<=50000:
    print("Medium")
else:
    print("High")'''       

'''
student=float(input("percentage:"))
if student>=90:
    print("Distinction")
elif student>=75:
    print("First class")
elif student>=60:
    print("Second") 
elif student>=35:
    print("Pass class")
else:
    print("Fail") '''   
           
'''
b=int(input("enter:"))
if b<0:
    print("Less than 0")
elif 0<=b<=50:
    print('Between 0 and 50')
elif 51<=b<=100:
    print("BETWEEN 51 and 100")        
else:
    print("Greater than 100")'''

'''mobile=int(input("mobile battery percentage:"))
if mobile<20:
    print("Low")
elif mobile<50:
    print("Medium")
elif mobile<85:
    print("High")
else:
    print("Fully Charged")'''            

'''
amount= int(input("enter amount:"))
if amount<500:
    print("20% discount")
elif amount<1000:
    print("50% dicount")
else:
    print("75% dicount")'''    
'''

n=int(input())
if n<100:
    print("Slow")
elif  n<400:
    print("Average")
elif n<900:
    print("Fast")
else:
    print("very Fast") ''' 
'''
height=float(input())
if height<=4.0:
    print("Short")
elif height<=5.0:
    print("Average")
else:
    print("Tall")'''

'''
bmi=float(input())
if bmi<18.5:
    print("Underweight")
elif bmi<25:
    print("N0rmal weight")
elif bmi<30:
    print("Over weight")
else: 
    print("Obese")    '''

'''
n=int(input())
if n==1:
    print("Sunday")
elif n==2:
    print("Monday")
elif n==3:
    print("Tuesday")
elif n==4:
    print("Wednesday")
elif n==5:
    print("Thursday")
elif n==6:
    print("Friday")
elif n==7:
    print("Sunday")
else:
    print("Invalid day")  '''    

'''a=int(input("enter:"))
if a==1:
    print("January")
elif a==2:
    print("February")
elif a==3:
    print("March")
elif a==4:
    print("April")
elif a==5:
    print("May")
elif a==6:
    print("June")
elif a==7:
    print("July")
elif a==8:
    print("August")
elif a==9:
    print("September")
elif a==10:
    print("October")
elif a==11:
    print("November")
elif a==12:
    print("December")
else:
    print("Invalid month")   '''                                                      
'''
color=input("enter:").lower()
if color=='red':
    print("Stop")
elif color=="yellow" :
    print("Ready")
elif color=="green":
    print("Go")
else:
    print("Invalid signal") '''

'''
fruit=input("enter:").lower()
if fruit in ["apple","red drgon","strawberry","cherry"]:
    print("Red")
elif fruit in ["banana","lemon","mango"]:
    print("yellow")
elif fruit in ["orange","papaya"] :
    print("Orange")
elif fruit in ["grape","kiwi","guava"]:
    print("Green")
else:
    print("unknown fruit category") ''' 

'''
lang=input("enter PL:").lower()
if lang in ["c","c++","rust","go"]:
    print("complied language")
elif lang in ["python","javascript","ruby","php"]:
    print("Interpreted language")
elif lang in ["java","c#"]:
    print("Hybrid language(complied & Interpreted)")
else:
    print("language not recognized")  '''
'''
marks=int(input())
if 35<= marks<75:
    print("Pass")
elif marks<35:
    print("Fail")
else:
    print("Distinction") '''      

'''
units=int(input("enter:"))
if units <=100:
    print("Low consumption")
elif units<=300:
    print("Moderate consumption")
elif units<=500:
    print("High consumption")
else:
    print("Premium consumption") ''' 
'''
amount=int(input("Enter a package:"))
if amount>=10000:
    print("Platinum membership")
elif amount>=5000:

    print("Gold membership")
elif amount>=2000:
    print("Silver membership")
else:
    print("Broze memebership") '''   


'''score=int(input("enter:"))
if score>=90:
    print("Excellent")
elif score>=75:
    print("Good")
elif score>=50:
    print("Average")
else:
    print("Don not waste time study hard")'''    
            

'''age=int(input("enter age:"))
if age <=6:
    print("Kids ticket")
elif age<=17:
    print("Student ticket")
elif age<=60:
    print("Adult ticket")
else:
    print("Senior citizen ticket")        
'''

'''
ch=input("enter character:")
if "A"<=ch<="Z":
    print("Uppercase Letter")
elif "a"<=ch<="z":
    print("Lowercase Letter")
elif "0"<=ch<="9":
    print("Digit") 
else:
    print("special character")       
         '''
'''
year=int(input('enter year'))
if year%400==0:
    print("Centuary Leap year")
elif year%100==0:
    print("Centuary year")
elif year%4==0 :
    print("LEAP year")
else:
    print("common year")'''
'''
a=int(input("enter first number:"))
b=int(input("enter second number"))
c=int(input("enter third number"))
if a==b==c:
    print("All numbers Equal")
else:
    if a>=b and a>=c:
        print("a is largest")
    elif b>=a and b>=c:
        print("b is largest")
    else:
        print("c is largest")
    if a<=b and a<=c:
        print("a is smallest")
    elif b<=a and b<=c:
        print("b is smallest")
    else:
        print("c is smallest")'''
'''
percentage=float(input("enter percentage:"))
if percentage>=90:
    print("100% scholarship")
elif percentage>=75:
    print("50% scholarship")
elif percentage>=60:
    print("25% schilarship")
else:
    print("no scholarship") '''           

                
'''login_attempts=int(input("enter a number"))
if login_attempts<=1 :
    print("security level:Normal")
elif login_attempts<=3:
    print("security level:Warning")
elif login_attempts<=5:
    print("security level:High alert")
else:
    print("security level:Account Locked") '''                        


'''
price=int(input("enter price:"))
if price>=500:
    print("VIP ticket")
elif price>=300:
    print("Premium ticket")
elif price>=150:
    print("General ticket")
else:
    print("stand ticket")  '''          
'''
score=int(input("Enter score:"))
if score>=100:
    print("Outstanding performance")
elif score>=50:
    print("Good performance")
elif score>=30:
    print("Decent performance")
elif score>0:
    print("low performance")
else:
    print("Duck")            
               '''
    
'''         
level=float(input("enter water level:"))
if level>=90:
    print(" Water Tank Full")
elif level>=50:
    print("Water Tank Half Full")
elif level>=20:
    print("Water Tank Low")
else:
    print("Tank Empty")   ''' 

'''
speed=float(input("enter train speed in km/hr:"))
if speed>=200:
    print("Bullet Trian")
elif speed>=130:
    print("Super fast train")
elif speed>=80:
    print("Express Train")
else:
    print("Passanger/General Train")   '''

'''
rating=float(input("Enter Product Rating"))
if rating>=4.5:
    print("Excellent")
elif rating>=3.0:
    print("Good")
elif rating>=2.5:
    print("Average")
else:
    print("poor")    '''        


