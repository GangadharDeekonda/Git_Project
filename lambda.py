# lambda
# =========
#1.write a lambda function to add two numbers
'''a=lambda x,y : x+y
print(a(int(input('enter first number:')),int(input('enter second number:'))))'''

#2.write a lambda function to find the square of a number
'''b=lambda i: i*i
print(b (int(input())))'''

#3.write a lambda fuction to find the cube of a number
'''b=lambda i: i**3
print(b (int(input())))'''

#4.write a lambda function o check whether a number is even or odd
'''a=lambda n: 'Even' if n%2==0 else 'odd' 
print(a(int(input('enter a number : '))))'''

#5.write a lambda function to find the greater of two numbers
'''a=lambda x,y : x if x>y else y
print(a(int(input('enter a number:')),int(input('enter b number: '))))'''

#6.write  a lambda function to find the smallest of two numbers
'''a = lambda x,y : x if x<y else y
print(a(int(input()),int(input()))) '''

#7. write a lambda function to calculate the area of a rectangle
'''a= lambda l,w : l*w
print(a(int(input()),int(input())))'''

#8.write a lambda function to convert celsius into fahreneit
'''f = lambda c: (c * 9/5) + 32
print(f(25))'''

#9.write a lambda function to calculate the simple interest
'''w=lambda p,t,r: (p*t*r)/100
print(w(int(input('enter p:')),int(input('enter t:')),int(input('enter r:'))))'''

#10.write a lambda function to check whether a number is divisible by 5
'''w=lambda n : 'divisible by 5' if n%5==0 else 'not divisible by 5'
print(w(int(input('enter a number: '))))'''

#11.write a lambda function to find the sum of three numbers
'''w= lambda a,b,c : a+b+c
print(w(int(input()),int(input()),int(input())))'''

#12.write a lambda function to return the last character of a string
'''w=lambda a: a[-1]
print(w(input()))'''

#13.write a lambda function to check whether a string is palindrome 
'''w=lambda a: 'The given word Palindrome' if a==a[::-1] else 'Not Palindrome'
print(w(input()))'''

#14.write a lambda function to find length of string
'''w= lambda a: len(a)
print(w(input()))'''

#15.write a lambda function to calculate the power of a number
'''w=lambda a,b : a**b
print(w(int(input('enter number:')),int(input('enter power number:'))))'''

#16.write a lambda function to check whether a number is positive ,negative or zero
'''w=lambda a: 'positive' if a>0 else 'negative' if a<0 else "Zero"
print(w(int(input('enter number: '))))'''

#17.write a lambda function to find maximum of three numbers
'''w=lambda a,b,c : max(a,b,c)
print(w(int(input()),int(input()),int(input())))'''

#18.write a lambda function to calculate the percentage of marks obtained
'''w=lambda a,b : (a/b)*100
print(w(int(input('enter total obtained marks:')),int(input('enter total marks :'))))'''

#19.write a lambda function to check whether a given year is a leap year
'''w= lambda a: 'Leap year' if a%400==0 or  a%4==0 and a%100!=0 else 'Not Leap year'
print(w(int(input('enter a year:'))))'''

#20.write a lambda function to return the first character of a string
'''w= lambda a: a[0]
print(w(input()))'''


# map()
# ==============

#21.Use map() to generate squares of all members from [1,2,3,4,5]
'''a=[1,2,3,4,5]
print(list(map(lambda i : i**2, a)))'''

#22.Use map() to generate cubes of all numbers from [1,2,3,4,5]
'''a=[1,2,3,4,5]
print(list(map(lambda i : i**3,a)))'''

#23.USe map() to convert all strings into uppercase from ["python","java","django"]
'''a=["python","java","django"]
print(list(map(lambda i: i.upper(),a)))'''

#24.Use map() to to convert all strings into lowercase from["PYTHON","JAVA","DJANGO"]
'''a=["PYTHON","JAVA","DJANGO"]
print(list(map(lambda i: i.lower(),a)))'''

#25.USe map() to add 10 to every number in [10,20,30,40,50]
'''a=[10,20,30,40,50]
print(list(map(lambda i: i+10,a)))'''

#26.Use map() to calculate the lenghth of each of each word from ["Python","Java","Django","React"]
'''a=["Python","Java","Django","React"]
print(list(map(lambda i:len(i),a)))'''

#27.Use map() to convert a list of temperatures from Celsius to Fahernheit
'''a = list(map(float, input("Enter temperatures: ").split()))
print(list(map(lambda i: (i * 9/5) + 32, a)))'''

#28.Use map() to multiply every number by 5 from [1,2,3,4,5]
'''a= [1,2,3,4,5]
print(list(map(lambda i : i*5,a)))'''

#29.Use map() to extract the first character of every word from from ["Apple","Banana","Cherry"]
'''a=["Apple","Banana","Cherry"]
print(list(map(lambda i :i[0],a)))'''

#30.USe map() to convert a list of numbers into their string representatins
'''a=list(map(int,input().split()))
print(list(map(lambda i : str(i),a)))'''

#31.Use map() to add corresponding elements from two lists:[10,20,30,40] [1,2,3,4]
'''a=[10,20,30,40]
b=[1,2,3,4]
print(list(map(lambda x,y:x+y,a,b)))'''

#32.USe map() to calculate the sum of digits of every number from [123,456,789]
'''a=[123,456,789]
print(list(map(lambda i: sum(map(int,str(i))),a)))'''

#33.Use map() to reverse every string from ["python","java","django"]
'''a=["python","java","django"]
print(list(map(lambda i: i[::-1],a)))'''

#34.Use map() to to calculate the area of multiple rectangles using length and breadth lists
'''l=list(map(int,input().split()))
b=list(map(int,input().split()))
print(list(map(lambda x,y :x * y,l,b)))'''

#35.Use map() to convert a list of marks into grades based on given conditions
'''a=list(map(int,input().split()))
print(list(map(lambda x: 'A' if x >= 90 else 'B' if x >= 80 else 'C' if x >= 70 else 'D' if x >= 50 else 'F',a)))'''

#36.Use map()  to repalce every negative number with its positive number
'''a=list(map(int,input().split()))
print(list(map(lambda i : abs(i),a)))'''

#37.Use map() to generate multiplication table results for 5
'''a= [1,2,3,4,5,6,7,8,9,10]
print(list(map(lambda i : i*5,a)))'''

#38.Use map() to extract the last character of every word from ["Python","Django","Java"]
'''a= ["Python","Django","Java"]
print(list(map(lambda i: i[-1],a)))'''

#39.Use map() to calculate the square root of every number in [16,25,36,49,64]
'''a=[16,25,36,49,64]
print(list(map(lambda i : i**0.5, a )))'''

#40.Use map() to combine corresponding first and last names from two lists
'''first=['Gangadhar','Aditya','Ganesh','Vikram']
last=['Sai','Ram','Charan','Deva']
print(list(map(lambda x,y : x+'  '+y,first,last)))'''
# filter()
#===========
#1.From a given list of intergers ,extract all the numbers which are greater than 10
'''a=list(map(int,input().split()))
print(list(filter(lambda i : i if i>10 else None ,a)))'''
# or
'''a=eval(input())
print(list(filter(lambda i: i>10,a)))'''

#2.FRom a given list, find all the even numbers
'''a=eval(input())
print(list(filter(lambda i: i%2==0,a)))'''

#3.From a given list, extract all the string values, also check whether the string is Palindrome or not.
'''a=eval(input())
b=list(filter(lambda a: type(a)==str,a))
c=list(map(lambda b : 'True' if b==b[::-1]  else 'False',b))
print(c)'''

#reduce()
#===========
#1. From a given list, find the sum of the all integers
'''from functools import reduce
a=eval(input())
b=list(filter(lambda a: type(a)==int,a))
c=reduce(lambda b,c: b+c,b)
print(c)'''

#2. From a given list, find the product of the all integer
'''from functools import reduce
a=eval(input())
b=list(filter(lambda a: type(a)==int,a))
c=reduce(lambda b,c: b*c,b)
print(c)'''

#.3.From a given list, find the largest integers
'''from functools import reduce
a=eval(input())
b=list(filter(lambda a: type(a)==int,a))
c=reduce(lambda b,c:b if c<b else c,b)
print(c)'''

#4.From a given list, find the smallest integers
from functools import reduce
a=eval(input())
b=list(filter(lambda a: type(a)==int,a))
c=reduce(lambda b,c : b if b>c else c,b)
print(c)
 

