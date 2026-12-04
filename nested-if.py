##Instagram Login Page
'''username=input("enter name:")
password=input("enter pswd:")
un="Gangadhar"
pswd="Python@123"
if un==username and password==pswd:
    print(f'{username} succesfully logged in')
elif un!=username:
    print('username does not exit')
else:
    print('Invalid credentials')      

# Example 2: Check Perfect Leap Year
year=int(input("enter:"))
if year%4==0:
    if year%100==0:
        if year%400==0:
            print('perfect leap year')
        else:
            print("not a perfect year")
    else:
        print('leap year')
else:
    print('not aleap year')        

#Example 3: Largest of Three Numbers
a=int(input('enter num a:'))
b=int(input('enter num b:'))
c=int(input('enter num c:'))
if a>b:
    if a>c:
        print('a is largest')
    elif a==c:
        print('a and c are equal and largest')
    else:
        print('c is largest')
elif a==b:
    if a>c:
        print('a and b are equal and largest')
    elif a==c:
        print('a b c all equal')
    else:
        print('c ic largest')
else:
    if b>c:
        print('b is lagest')
    elif b==c:
        print('b and c are equal')
    else:
        print('c is largest')        

#4. Create a Snapchat Login Page.
username = input('enter username:')
password=input('enter password:')
un='gangadhar'
pswd='Ganga@123'
if un==username and pswd==password:
    print(f'{un} is suucessfully logined in sanp')
elif un!=username:
    print('usernmae is wrong')
else:
    print('inavalid credentials')     


#5. Check whether a number is Positive, Negative, or Zero using Nested if
a=int(input('enter a num:'))
if a>=0:
    if a==0:
        print("zero")
    else:
        print("positive")
else:
    print('negative')    


#6. Find the Smallest of 3 Numbers using Nested if.
a=int(input('enter a number:'))
b=int(input('enter b number:'))
c=int(input('enter c number:'))
if a<b:
    if a<c:
        print('a is smallest')
    elif a==c:
        print(' and c are equal')
    else:
        print('c is smallest')
elif a==b:
    if a<c:
        print('a is smallest') 
    elif a==c:
        print('a b c are equal')
    else:
        print('c is smalllest')
else:
    if b<c:
        print('b is smallest')
    elif b==c:
        print('a is smallest') 
    else:
        print('c is smallest')    

#7. Check whether a student is eligible for a scholarship.
#Conditions:
#* Marks >= 75
#* Attendance >= 80%
marks=int(input('enter marks : '))
attendance=float(input('enter attendance : '))
if marks>=75:
    if attendance>=80:
        print('student eligible for scholarship')
    else:
        print('student not eligible for scholarship')
else:
    print('not eligible for scholarship')     '''

#8. ATM Login Program
#* Verify PIN.
#* If PIN is correct, display balance.
#* Otherwise display Invalid PIN.
'''username=input('enter username : ')          
pin=int(input('enter pin : '))
un='gangadhar'
p=1112
if un ==username :
    if p==pin:
        print('pin is correct , your balance is 5000')
    else:
        print('INcorrect pin')
else:
    print('Inavalid acount')'''

#9. Check whether a person is eligible for voting.
#Conditions:
#* Age >= 18
#* Citizen = Yes            
'''age=int(input('enter age : '))
citizen=input('enter andhra pradesh yes/no : ')
if age>=18:
    if citizen=='yes':
        print('person eligible for vote')
    else:
        print('not eligible for vote')
else:
    print('not eligible for vote') '''

#10. Create a Gmail Login Page using Nested if.          
'''username=input('enter username : ')
password=input('enter password : ')
email='gangadhar@gmail.com'
pswd='Ga@123'
if username==email:
    if password==pswd:
        print(f'{username} is successfully login into email account')
    else:
        print('Incorrect password !!!')
else:
    print("Inavlid email !!! ") '''

a=int(input("enter a number: "))
b=int(input("enter b number: "))
c=int(input("enter c number: "))
d=int(input("enter d number: "))
if a>b:
    if a>c:
        if a>d:
            print('a is larest')
        else:
            print('d is largest')
    else:
        if c>d:
            print('c is largest')
        else:
            print('d is larest')
elif a==b==c==d:
    print('abcd all are equal')            
else:
    if b>c:
        if b>d:
            print('bis largest') 
        else:
            print('d is largest')
    else:
        if c>d:
            print('c is largest')
        else:
            print('d is largest')                          
                       
    

               
