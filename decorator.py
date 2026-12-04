#1.
'''def my_decorator(func):
    def inner(*args, **kwargs):
        print('make login first')
        func(*args, **kwargs)
        print('make logout')
    return inner
@my_decorator
def sharing_reels():
    print('Share the reel')


@my_decorator
def comment():
    print('make the comment')
   
@my_decorator
def watch_reel():
    print('watch the reel')    
        

watch_reel()
comment() 
sharing_reels()'''

#2.WAP to create
'''import time 
def calculate_time(func):
    def inner(*args, **kwargs):
        st=time.time()
        func(*args, **kwargs)
        et=time.time()
        tt=et-st
        print(f'\nTime taken to excute is {tt:.5f} seconds')
    return inner
@calculate_time
def natural_numbers(n):
    for i in range(1,n+1):
        print(i,end=' ')
               
natural_numbers(int(input('enter number: ')))
@calculate_time 
def lcm_number(a,b):
    lcm=max(a,b)
    for i in range(lcm, a*b+1):
        if i%a==0 and i%b==0:
            print(f'LCM is :{i}')
            break
    print(f'HCF is : {a*b//i}')    
lcm_number(int(input('first number:')),int(input('second number:'))) '''

#3.Create a decorator which will be delay the program execution by 5 seconds
'''import time 
def delay(func):
    def inner(*args, **kwargs):
        print('wait for 5 seconds')
        time.sleep(5)
        func(*args, **kwargs)
        print('excution completed')
    return inner
@delay
def loading():
    print('try again')
loading() '''

#4.create a decorator which will display a random 4 digit otp after executing the program
'''import random 
def number(func):
    def inner(*args, **kwargs):
        print('your otp coming')
        func(*args, **kwargs)
        print(random.randint(1000,9999))
    return inner
@number
def otp():
    print('otp  ')
otp() '''

'''a={i for i in range(1,51)}
print({i for i in range(2,51) if all(i%j!=0 for j in range(2,i))})'''
'''
def gangadhar(a):
    def inner(*args, **kwargs):
        print('which course you want join') 
        a(*args, **kwargs)
        print('regular attend and study hard until you placed... ')

    return inner
@gangadhar
def  python(n):
    print(f'this course tou want {n}')
python(input('enter your course:'))  
'''
'''def adding(a):
    l=a
    return a,l**3
@adding
def balu(a):
    return a*2
x=balu(2)
print(x)'''

import time 
import random
import keyword
def times(func):
    def inner(*args, **kwargs):
        st=time.time()
        print('Before time')
        func(*args,**kwargs)
        et=time.time()
        tt=et-st
        print(f'\nTime taken to excute is {tt:.5f} seconds')
        print(random.choice(keyword.kwlist))
    return inner
@times
def python(a):
    print('this  is the keyword ')
python(input())    

        
         
        





