'''i=1
while i<6:
    print(i)
    i+=1'''
'''
i=1
while i<=5:
    print(i)
    i+=1'''


'''i=7
while i>=1:
    print(i)
    i -=1'''

'''i=1
while i<=10:
    print(f'8 * {i} = {8*i}')
    i+=1'''

'''n= int(input())
i=1
while i<=n:
    print(i)
    i+=1'''
'''
n=int(input())
i=1
while i<=n:
    print(2*i)
    i+=1'''
'''

i=1
while i<=15:
    print(2*i)
    i+=1'''
'''

i=1
while i<=15:
    print(2*i-1)
    i+=1  '''
'''
n=int(input())
i=1 
while i<=n:
    print(2*i-1)
    i+=1 '''
'''
n=int(input("enter:"))
i=n
while i>=0:
    print(2*i-1)
    i-=1'''


'''n=int(input())
i=n
while i>0:
    print(2*i)
    i-=1'''
'''
i=15
while i>=0:
    print(2*i)
    i-=2'''

'''
i=15
while i>=0:
    print(2*i-1)
    i-=1'''

'''
i=30
while i>=1:
    print(i)
    i-=1'''

'''
i=15
while i>0:
    print(2*i-1)
    i-=1'''
'''
i=1
while i<=10:
    print(i)
    i+=1'''
'''
i=10
while i>=1:
    print(i)
    i-=1'''
'''
i=1
while i<=10:
    print(2*i)
    i+=1'''
'''
i=1
while i<=10:
    print(2*i-1)
    i+=1'''
'''
user=int(input("Enter:"))
i=1
while i<=10:
    print(f'5*{i}={5*i}')
    i+=1'''
'''
i=1
sum=0
while i<=10:
    sum+=i
    i+=1
print(sum)'''
'''
i=2
sum=0
while i<=20:
    sum+=i
    i+=2
print(sum)  '''

'''
i=1
count=0
while i<=50:
    count+=1
    i+=1
print(count) '''   

'''    
i=1
product=1
while i<=5:
    product*=i
    i+=1
print(product)  '''   

'''i=1
sum=0
while i<=25:
    sum +=i
    i+=2
print(sum) '''   
'''
i=1
while i<=50:
    print(i)
    i+=1 '''   

'''
i=50
while i>=1:
    print(i)
    i-=1'''
    


'''
i=1
while i<=99:
    print(2*i-1)
    i+=1'''

'''i=1
total=0
while i<=100:
    total+=i
    i+=1
print("sum=",total)'''    

'''user=int(input("Enter:"))
i=1
while i<=10:
    print(f'7*{i}={7*i}')
    i+=1 '''

'''
n=int(input())
count=0
while n>0:
    count+=1
    n//=10
print("number of digits:",count) '''

'''n=int(input())
total=0
while n>0:
    total+=n%10
    n//=10
print("sum of digits:",total)'''  

'''n=int(input())
rev=0
while n>0:
    digit=n%10
    rev =rev * 10 + digit
    n//=10
print("Reverse:",rev)'''

'''i=1
while i<=20:
    print(i,i*i)
    i+=1'''

'''numbers=[]
i=1
while i<=5:
    num=int(input("Enter Number:"))
    numbers=numbers+[num]
    i+=1
print(numbers)'''


'''names=[]
i=1
while i<=5:
    a=input("Enter a name:")
    names=names+[a]
    i+=1
print(names)'''

'''
cities=[]
i=1
while i<=5:
    city=input("Enter a city:")
    cities=cities+[city]
    i+=1
print(cities) '''

'''
numbers=[]
while True:
    num=int(input("Enter Number:"))
    if num==0:
        break
    numbers=numbers+[num]
print(numbers)'''
'''
numbers=set()
i=1
while i<=5:
    num=int(input("Enter number:"))
    numbers=numbers+[num]
    i+=1
print(numbers)  '''

'''
i = 1

while i <= 5:
    num = int(input("Enter number: "))
    numbers = numbers | {num}
    i += 1

print(numbers)'''


'''
d={}
i=1
while i<=5:
    d[i*7]=(i*7)**3
    i+=1
print(d) '''

'''d={}
i=10
while i>=1:
    d[i*i]=i
    i-=1
print(d) '''
'''
d={}
i=0
while i<=400:
    if i%3==0 and i%7==0:
        d[i]=i*i
    i+=1
print(d)'''

'''i=1
d={}
while  i<=5:
    k=input()
    v=input()
    d[k]=v
    i+=1
print(d) '''


'''d={}
students=int(input())
i=1
while i<=students:
    name=input()
    marks=int(input())
    d[name]=marks
    i+=1
print(d)    

'''
'''
d={}
employees=int(input("enter:"))
i=1
while i<=employees:
    emp_id=int(input("emp id:"))
    emp_name=input("emp name:")
    d[emp_id]=emp_name
    i+=1
print(d)'''

'''
d={}
products=int(input("enter:"))
i=1
while i<=products:
    p_name=input("enter name:")
    p_id=int(input("enter id:"))
    d[p_name]=p_id
    i+=1
print(d)'''

'''
d={}
countries=int(input("enter:"))
i=1
while i<=countries:
    country=input("enter country:")
    captial=(input("enter captial:"))
    d[country]=captial
    i+=1
print(d)'''
'''
d={}
numbers=int(input("enter:"))
i=1
while i<=5:
    stu_rollnum=int(input("enter num:"))
    stu_name=input("enter name:")
    d[stu_name]=stu_rollnum
    i+=1
print(d)    '''

'''
d={}
i=1
while i<=5:
    emp_id=int(input("enter id :"))
    emp_name=input("enter name:")
    d[emp_id]=emp_name
    i+=1
print(d)    
    
    '''


'''d={}
i=1
while i<=5:
    product_id=int(input("enter id:"))
    product_name=input("enter name:")
    d[product_id]=product_name
    i+=1
print(d)    '''



'''d={}
i=1
while i<=5:
    country=input("enter country:"))
    capital=input("enter capital:")
    d[country]=capital
    i+=1
print(d)'''

'''d={}
i=1
while i<=5:
    state_name=input("enter state:")
    capital=input("enter capital:")
    d[state_name]=capital
    i+=1
print(d)'''

'''
d={}
i=1
while i<=5:
    sub_code=int(input("enter code:"))
    sub_name=input("enter name:")
    d[sub_code]=sub_name
    i+=1
print(d)'''

'''
d={}
i=1
while i<=5:
    mob_number=int(input("enter number:"))
    owner_name=input("enter name:")
    d[mob_number]=owner_name
    i+=1
print(d)'''

'''
d={}
i=1
while i<=5:
    mob_number=int(input("enter number:"))
    owner_name=input("enter name:")
    d[mob_number]=owner_name
    i+=1
print(d)'''

'''
d={}
i=1
while i<=5:
    veh_number=int(input("enter number:"))
    owner_name=input("enter name:")
    d[veh_number]=owner_name
    i+=1
print(d)'''


'''
d={}
i=1
while i<=5:
    books_id=int(input("enter id:"))
    book_name=input("enter name:")
    d[books_id]=book_name
    i+=1
print(d)'''
'''
t=()
i=1
while i<=5:
    s=int(input("enter:"))
    t=t+(s,)
    i+=1
print(t)'''    


'''
d={}
i=1
while i<=5:
    course_id=int(input("enter id:"))
    course_name=input("enter name:")
    d[course_id]=course_name
    i+=1
print(d)'''

'''d={}
i=1
while i<=5:
    dep_id=int(input("enter id:"))
    dep_name=input("enter name:")
    d[dep_id]=dep_name
    i+=1
print(d)'''

'''d={}
i=1
while i<=5:
    customer_id=int(input("enter id:"))
    customer_name=input("enter name:")
    d[customer_id]=customer_name
    i+=1
print(d)'''
'''
d={}
i=1
while i<=5:
    hospital_id=int(input("enter id:"))
    hospital_name=input("enter name:")
    d[hospital_id]=hospital_name
    i+=1
print(d)  '''

'''
d={}
i=1
while i<=5:
    teacher_id=int(input("enter id:"))
    teacher_name=input("enter name:")
    d[teacher_id]=teacher_name
    i+=1
print(d)'''

'''
d={}
i=1
while i<=5:
    college_code=int(input("enter code:"))
    colleg_name=input("enter name:")
    d[college_code]=colleg_name
    i+=1
print(d)'''

'''
d={}
i=1
while i<=5:
    website_name=int(input("enter name:"))
    website_URL=input("enter url:")
    d[website_name]=website_URL
    i+=1
print(d)'''

'''
d={}
i=1
while i<=5:
    user_name=int(input("enter name:"))
    password=int(input("enter password:"))
    d[user_name]=password
    i+=1
print(d)'''

'''
d={}
i=1
while i<=5:
    product_name=input("enter name:")
    product_price=int(input("enter price:"))
    d[product_name]=product_price
    i+=1
print(d)'''
'''
d={}
i=1
while i<=5:
    student_name=input("enter name:")
    student_marks=int(input("enter marks:"))
    d[student_name]=student_marks
    i+=1
print(d)'''
'''
d={}
i=1
while i<=5:
    emp_name=input("enter name:")
    emp_salry=int(input("enter salary:"))
    d[emp_name]=emp_salry
    i+=1
print(d)
'''
'''
d={}
i=1
while i<=5:
    emp_name=input("enter name:")
    emp_salry=int(input("enter salary:"))
    d[emp_name]=emp_salry
    i+=1
print(d)
'''

'''
d={}
i=1
while i<=5:
    city_name=input("enter name:")
    city_pincode=int(input("enter pincode:"))
    d[city_name]=city_pincode
    i+=1
print(d)'''


'''
d={}
i=1
while i<=5:
    village_name=input("enter name:")
    village_population=int(input("enter population:"))
    d[village_name]=village_population
    i+=1
print(d)'''

'''
d={}
i=1
while i<=5:
    country_name=input("enter name:")
    currency_name=input("enter currency name:")
    d[country_name]=currency_name
    i+=1
print(d)'''


'''
word=input()
s=''
i=0
while i<len(word):
    if i%2==1:
        s=s+word[i]
        i+=1
print(s) '''
#reverse a word
'''n=input()
s=''
i=len(n)-1
while i>=0:
    
    s=s+n[i]
    i-=1
print(s) '''  

   
'''
n=eval(input())
l=[]
i=0
while i<len(n):
    if type(n[i]) in [int,float,complex,bool]:
    l=l+n[i]
    i+=1
print(l) '''
'''
n=eval(input())
l=[]
count=0
i=0
while i<len(n):
    if type(n[0])!=type(n[i]):
        count+=1
        i+=1
if count == 0:
    print('Homogenous')
else:
    print('hetrogenous')            
        
        '''

'''n=eval(input())
l=[]
i=0
while i<len(n):
    if n[i] not in l:
        l.append(n[i])
        i+=1
print(l)  '''      

    
'''
n=eval(input())
l=[]
i=0
while i<len(n):
    if n[i] not in l:
        l.append(n[i])
        i+=1
print(l)    '''
'''a=1
b=3
print(a+b)'''
'''
d={}
i=1
while i<=5:
    programming_lang=input()
    creators=input()
    d[programming_lang]=creators
    i+=1
print(d)    
'''
'''
d={}
i=1
while i<=5:
    op_system=input("enter op")
    developers=input("enter devp:")
    d[op_system]=developers
    i+=1
print(d) '''

'''    
d={}
i=1
while i<=5:
    cricket_player=input("enter player_name:")
    team=input("enter team:")
    d[cricket_player]=team
    i+=1
print(d)''' 

'''
d={}
i=1
while i<=5:
    movies=input("enter movie_name:")
    directors=input("enter dir-name:")
    d[movies]=directors
    i+=1
print(d)'''

'''
d={}
i=1
while i<=5:
    books=input("enter book_name:")
    author=input("enter author_name:")
    d[books]=author
    i+=1
print(d)'''

'''
d={}
i=1
while i<=5:
    corses=input("enter course_name:")
    fees=int(input("enter fee:"))
    d[corses]=fees
    i+=1
print(d)'''

'''
d={}
i=1
while i<=5:
    students=input("enter student_name:")
    CGPA=float(input("enter cgpa:"))
    d[students]=CGPA
    i+=1
print(d)'''

'''
d={}
i=1
while i<=5:
    employees=int(input("enter employees:"))
    dept=input("enter dept:")
    d[employees]=dept
    i+=1
print(d)'''

'''
d={}
i=1
while i<=5:
    products=int(input("enter product_name:"))
    quantity=input("enter quentity:")
    d[products]=quantity
    i+=1
print(d)'''

'''
d={}
i=1
while i<=5:
    Bank_name=input("enter bank_name:")
    IFSC_code=input("enter ifsccode:")
    d[Bank_name]=IFSC_code
    i+=1
print(d)'''

'''
d={}
i=1
while i<=5:
    Email_ID=input("enter email_id:")
    user_name=input("enter name:")
    d[Email_ID]=user_name
    i+=1
print(d)'''

'''a=input("enter:").split()
d={}
i=0
while i<len(a):
    d[a[i]]=len(a[i])
    i+=1
print(d)'''
'''
n=input().split()
d={}
i=0
while i<len(n):
    j=0
    vowels=''
    while j<len(n(i)):
        if n[i][j] in 'aeiouAEIOU':
            vowels+=n[i][j]
        i+=1
    d[n[i]] =vowels
print(d)  '''

'''a=input().split()
d={}
i=0
while i<len(a):
    j=0
    count=0
    while j<len(a):
        if a[i][j]=='a':
            count+=1
        j+=1
    d[a[i]]=count
    i+=1
print(d) '''

'''a= input().split()
d={}
i=0
while i<len(a):
    j=0
    u,b='', ''
    while j<len(a[i]):
        if a[i][j] in u:
            b+=a[i][j]
        else:
            u+=a[i][j]    
            
        j+=1
    d[a[i]]=b
    i+=1
print(d)'''
'''
a= input().split()
d={}
i=0
while i<len(a):
    j=0
    u,b='',''
    while j<len(a[i]):
        if a[i][j]!=a[0][1] :
            b+=a[i][j]
        else:
            u+=a[i][j]   
            
        j+=1
    d[a[i]]=b
    i+=1
print(d)'''

'''
d={}
i=1
while i<=5:
    flight_num=int(input('enter number:'))
    airline_name=input("enter name:")
    d[flight_num]=airline_name
    i+=1
print(d)    '''


'''d={}
i=1
while i<=5:
    branch_code=int(input('enter branch_code:'))
    branch_name=input("enter branch_name:")
    d[branch_code]=branch_name
    i+=1
print(d)'''

'''
n=int(input("enter:"))
d={}
i=0
while i<n:
    student_num=int(input('enter student_num:'))
    student_name=input("enter student_name:")
    d[student_num]=student_name
    i+=1
print(d)'''



'''
n=int(input("enter:"))
d={}
i=0
while i<n:
    product_id=int(input('enter product_id:'))
    product_name=input("enter product_name:")
    d[product_id]=product_name
    i+=1
print(d)'''


'''
n=int(input("enter:"))
d={}
i=0
while i<n:
    emp_id=int(input('enter _id:'))
    emp_name=input("enter _name:")
    d[emp_id]=emp_name
    i+=1
print(d)'''   
'''
while True:
    data = input("Enter data: ")

    if data == "stop":
        break

    print("Stored:", data)

        
    while True:
    name = input("Enter student name: ")

    if name == "exit":
        break

    marks = input("Enter marks: ")

    print("Name:", name)
    print("Marks:", marks)   
'''
    

'''d={}
i=0
while True:
    user=input("enter:")
    if user=="stop":
        break
    id=int(input("enter:"))
    d[user]=id
    i+=1
print(d) '''   
'''
d={}
i=0
while True:
    stu_name=input("enter name:")
    if stu_name.lower()=='exit':
        break
    marks=int(input("enter marks:"))
    d[stu_name]=marks
    i+=1
print(d)'''

'''
d={}
i=0
while True:
    emp_id=input("enter id:")
    if emp_id=="quit":
        break
    emp_salary=int(input("enter"))
    d[emp_id]=emp_salary
    i+=1
print(d)''' 

    
   
'''a=input().split()
d={}
i=0
while i<len(a):
    j=0
    count=0
    while j<len(a):
        if a[i][j]=='a':
            count+=1
        j+=1
    d[a[i]]=count
    i+=1
print(d)   '''  
'''
n=int(input())
if n<2:
  print("not a prime number")
else:
  i=2
  flag=0
  while i<n:
    if n%2==0:
      flag+=1
    i+=1
  if flag==0:
    print("prime number")
  else:
    print('not a prime number')'''

'''
n=int(input())
i=n
s,p=0,1
while i>0:
    ld=i%10
    s+=ld
    p+=ld
    i//=10
if s==n:
    print("spy number")
else:
    print("it is not spy number") ''' 
'''
n=int(input("enter no:"))
l=0
i=n
while i>0:
    ld=i%10
    if ld>l:

        l=ld
    i//=10
print(f'from {n} , {l} is greater') '''


'''n=int(input("enter:"))
d={}
i=0
while i<n:
    keys=input("enter k::")
    values=input("enter v::")
    d[keys]=values
    
    i+=1
    values=values+[d]
print(values)'''


'''d={}
l=list(d)
i=0
while i<len(l):
    keys=input("enter k::")
    values=input("enter v::")
    d[keys]=values
    print(d[l][i])
    i+=1'''





'''
a={1:20,2:30,4:40}
l=list(a)
i=0
while i<len(l):
    print(a[l[i]],end=(" "))
    i=i+1'''



'''
d={}
i=0
while True:
    product_Id=input("enter id:")
    if product_Id=="done":
        break
    user_name=input("enter:")
    d[product_Id]=user_name
    i+=1
print(d)'''    
'''
d={}
i=0
while True:
    country_name=input("enter:")
    if country_name=='stop':
        break
    captial=input("enter captial:")
    d[country_name]=captial
    i+=1
print(d)'''

'''d={}
i=0
while True:
    book_name=input("enter book:")
    if book_name=="exit":
        break
    author=input("enter:")
    d[book_name]=author
    i+=1
print(d)'''  
'''

d={}
i=0
while True:
    user_name=input("enter:")
    if user_name=="done":
        break
    password=input("enter pswd:")
    d[user_name]=password
    i+=1
print(d) '''

'''
num=[]
i=1
while i<=5:
    num=num+[i]
    i+=1
print(num) '''

'''names=[]
i=1
while i<=5:
    enter_names=input("enter names:")
    
    names=names+ [enter_names] 
    i+=1 
print(names)'''

'''a=8234
while a>0:
    d=a%10
    a//=10
    
print(d)'''
    
#     c=c+1
#     i//=10
# while  i>0:
#     f=i//10*c
    
#     i//=10 
# print(f)
 # second largest number   
'''a=int(input("enter number:"))
l=0
sec=0

while a>0:
    digit=a%10

    if digit>l:
        
        
        sec=l
        l=digit
        
    elif digit>sec and digit != l:
        sec=digit
    a//=10
print("second largest number",sec)'''

'''n=int(input("enter num:"))
i=n
s=0
while i>0:
    ld=i%10
    fact=1
    while ld>0:
        fact=fact*ld
        ld=ld-1
    s+=fact
    i//=10
if s==n:
    print("strong number") 
else:
    print("NOT strong number")'''

'''
n=int(input())
i=-(n//2)
while i<=n//2:
    print(i,end=", ")
    i+=1'''

'''n=int(input('enter:'))
b=a=n
c=n%10
while n>0:
    n//=10
s=0
while b>0:
    ld=b%10
    s=s+ld
    b//=10
if n+c==s-n-c:
    print(f'{n} is xylem number')
else:
    print(f'{n} is pholem number') '''

'''import random
import time
a='ABCDEFGHIJKLMNOPQRSTUVWXYZ'
i=0
s='''

'''a=eval(input())
count=0
while len(a)>0:
    print(a.pop(),end=' ')
    count+=1
print(f'\n{count}') '''

#print all the odd multiples of 7 upto 100 in set
'''
a=set()
i=0
while i<=100:
    if i%7==0 and i%2==1:
        a.add(i)
    i+=1
print(a)    '''

#print dictionary apple a=1 p=2 l=1 e=1
'''
a=input()
d={}
i=0
n=0
while i<len(a):
    if a[i] in d:
        n+=1
    else:
        n=1
    d[a[i]]=n    
    i+=1
print(d)   '''

#Remove the highest occuring character from a string
#aaabbbccd------>aaaccd

'''s = input()
d = {}
i = 0
while i < len(s):
    if s[i] in d:
        d[s[i]]+=1
    else:
        d[s[i]]=1
    i+=1
print(d) ''' 

'''n=int(input())
i=1
while i<=n:
    print("*"*i)
    i+=1'''

'''i=1
while i<=50:
    print(i)
    i+=1'''
'''i=1
while i<=30:
    print(i,end=' ')
    i=i+2'''
'''i=2
while i<=40:
    print(i,end=' ')
    i=i+2'''
'''d={}
n=int(input('enter:'))
i=0
while i<n:
    keys=input('enter keys:')
    values=input('enter values:')
    d[keys]=values
    i+=1
print(d)
print(list(d))
j=list(d)
k=0
while k<len(j):
    print(d[j[k]])
    k+=1
i=0
g=d[i]
while i<len(d):
    if d[i]>g:
        g=d[i]
    i+=1
print(g) '''  



##keys=list(d.keys())
##i=0
##while i<len(keys):
##    print(keys[i])
##    i+=1    
##
##print(keys)

'''sum of digits     
n=int(input("enter a number:"))
i=0
sum=0
while i<n:
    ld=n%10
    sum+=ld
    n//=10
i+=1
print(sum) '''

'''palidrome
n=int(input("enter number:"))
i=n
rev=0
while i>0:
    ld=i%10
    rev=rev*10+ld
    i//=10
if rev==n:
     print(rev,"palindrome") '''   
'''toggle      
word=input("enter:")
s=""
i=0
while i<len(word):
    if 'a'<=word[i]<='z':
        s=s+chr(ord(word[i])-32)
    elif 'A'<=word[i]<='Z':
        s=s+chr(ord(word[i])+32)
    else:
        s+=word[i]
    i+=1
print(s) '''


#check given list is homogenous or heterogeneous
'''a=list(input('enter :'))
i=0
t=0
while i<len(a):
    if type(a[0])!=type(a[i]):
        t+=1
        
    i+=1
if t==0:
    print("homogenous")
    
else:
    print("heterogenous")'''
'''###2nd method
n=eval(input())
i=0
while i<len(n):
    if type(n[0])!= type(n[i]):
        print('heterogeneous')
        break
    i+=1
else:
    print("homogeneous")'''
##print first 10 natural numbers as keys ,and square of keys as values in dict.

'''d={}

i=1
while i<=10:
    d[i]=i**2
    i+=1
print(d) '''

##store all the N users,username and password in dictionary
'''n=int(input())
d={}
i=1
while i<=n:
    usr=input()
    pasw=input()
    d[usr]=pasw
    i+=1
print(d)   '''

##spy number
'''n=int(input())
i=n
s,p=0,1
while i>0:
    ld=i%10
    s+=ld
    p*=ld
    i//=10
    
if s==p:
    print("spy number"
else:
    print("not spy number")'''

###check given number is armstorng number or not
'''n=int(input())
a=b=n
s=0
digits=0
while a>0:
    digits+=1
    a//=10

while b>0:
    ld =b%10
    s+=(ld**digits)
    b//=10
if n == s:
    print("armstrong number")
else:
    print("not arm strong number")'''

''' #strong number
n=int(input())
s=0
i=n
while i>0:
    ld=i%10
    fact=1
    while ld>0:
        fact*=ld
        ld-=1
    s+=fact
    i//=10
if n==s:
    print("strong number")
else:
    print("not strong number")'''
'''    
a=input()
if a.endswith(".com"):
    print("Valid")
else:
    print("Invalid")'''

'''
n=int(input())
sum=0
while n>0:
    ld=n%10
    sum=sum+ld
    n=n//10   
print(sum)  '''

'''n=int(input())
n=abs(n)
p=1
while n > 0:
    ld=n%10
    p=p*ld
    n=n//10
print(p)'''

'''n=int(input())
n=abs(n)
sum=0
while n>0:
    ld=n%10
    sum=sum+ld
    n=n//10
print(sum) '''

'''i=1
while i<=20:
    print(i)
    i+=1'''
'''i=20
while i>=1:
    print(i)
    i-=1'''
'''n=int(input())
i=1
while i<=n:
    print(i)
    i+=1'''
'''n=int(input())
n=int(input())
while i>0:
    print(i)
    i-=1'''
'''n=int(input())
i=1
while i<=n:
    print(i*2)
    i+=1'''
'''n=int(input())
i=1
while i<=n:
    print(i)
    i+=2'''
'''n=int(input())
i=1
while i<=n:
    if i%2==0:
        print(i)
    i+=1'''

'''n=int(input())
i=1
while i<=10:
    print(f'5 x {i} = {5*i}')
    i+=1'''
'''
n=int(input())
i=1
sum=0
while i<=n:
    sum+=i
    i+=1
print(sum)            
'''
'''n=int(input())
i=1
sum=0
while i<=n:
    if i%2==0:
        sum+=i
    i+=1
print(sum)'''

'''n=int(input())
i=1
sum=0
while i<=n:
    if i%2==1:
        sum+=i
    i+=1
print(sum)''' 

'''n=int(input())
i=1
p=1
while i<=n:
    p*=i
    i+=1
print(p) '''

'''n=int(input())
i=1
sum=0
while i<=n:
    sum+=i**2
    i+=1
print(sum)    
'''
'''n=int(input())
i=1
sum=0
while i<=n:
    sum+=i**3
    i+=1
print(sum) '''

'''n=int(input())
i=1
fact=1
while i<=n:
    
    fact*=i
    i+=1
print(fact)'''

'''n=int(input())
i=1
while i<=n:
    if n%i==0:
        print(i)
    i+=1'''

'''n=int(input())
i=1
count=0
while i<=n:
    if n%i==0:
        count+=1
    i+=1
print("number of factors=",count)''' 

'''n=int(input())
i=1
sum=0
while i<n:
    if n%i==0:
        sum+=i
    i+=1      
if n==sum:
    print("perfect number")
else:
    print("not perfect number") '''

'''n=int(input())
i=n
count=0
while i>0:
    count+=1
    i//=10
print(count)'''

'''n=int(input())
i=n
sum=0
while i>0:
    ld=i%10
    sum+=ld
    i//=10
print(f'{n} is sum = {sum}') '''

'''n=int(input())
i=n
product=1
while i>0:
    ld=i%10
    product*=ld
    i//=10
print(f'{n} is product = {product}')'''

'''n=int(input())
n=abs(n)
i=n
sum=0
while i>0:
    ld=i%10
    sum+=ld
    i//=10
print(sum)    
'''
'''n=int(input())
n=abs(n)
i=n
product=1
while i>0:
    ld=i%10
    product*=ld
    i//=10
print(product)'''

'''n=int(input())
while n>0:
    first=n%10
    n//=10
print(f"first digit = {first}") '''

'''n=int(input())
while n>0:
    last=n%10
    break
    
print(last)''' 

'''n=int(input())
rev=0
i=n
while i>0:
    ld=i%10
    rev=rev*10+ld
    i//=10
if n==rev:
    print("number is palindrome")
else:
    print("not") '''

'''n=int(input())
i=n
count=0
while i>0:
    ld=i%10
    if ld%2==0:
        count+=1
    i//=10
print(count) '''

'''n=int(input())
i=n
count=0
while i>0:
    ld=i%10
    if ld%2!=0:
        count+=1
    i//=10
print(f'odd{count}')'''

'''
while True:
    n=int(input())
    if n%2==0:
        print("even number")
    else:
        print("odd number")'''
'''
while True:
    n=int(input())
    if n>0:
        print("positive") 
    elif n<0:
        print("negative")
    else:
        print("zero") '''
'''while True:
    n=int(input())
    if n%5==0:
        print("given number is divisible by 5")'''
'''a=input()
i=0
t=0
while i<len(a):
    t+=1
    i+=1
print(t)'''

'''n=input()
i=0
count=0
while i<len(n):
    if n[i] in "aeiouAEIOU":
        count+=1
    i+=1
print(count) '''


'''a=input()
i=0
count=0
while i<len(a):
    if a[i] not in "AEIOUaeiou":
        count+=1
    i+=1
print(count)'''

'''a=input()
i=0
count=0
while i<len(a):
    if "A"<=a[i]<="Z":
        count+=1
    i+=1
print(count)    '''
'''
a=input()
i=0
count=0
while i<len(a):
    if a[i] ==" ":
        count+=1
    i+=1
print(count) '''

'''a=input()
i=1

while i<len(a):
    print(a[i])
    i+=2'''
'''a=input()
i=0
while i<len(a):
    print(a[i])
    i+=2'''
'''a=input()
i=0
s=""
while i<len(a):
    if a[i]==" ":
        s+="_"
    else:
        s+=a[i]
    i+=1
print(s)'''
'''a=input()
i=0
s=""
while i<len(a):
    if a[i] not in "AEIOUaeiou":
        s+=a[i]
    i+=1
print(s)  ''' 

'''a=input()
sa=input()
i=0
f=-1
while i<len(a):
    if a[i]==sa:
        f=i
        break
    i+=1
print(f) 

a=input()
i=0
g=''
while i<len(a):
    if "a"<=a[i]<="z":
        g+=chr(ord(a[i])-32)
    i+=1
print(g)

#count number of words present in given message without using split().
a=input('Enter: ')
if a[0]!=" ":
    count=1
else:
    count=0
i=0
count=1                  
while i<len(a):
    if a[i]==" ":
        count+=1
    i+=1
print(count)

#check given strings are anagram or panagram#good--->gdoo is anagram ,,god is panagram
a=input()
b=input()
c,d=list(a),list(b)
i=0
count=' '
if len(a)==len(b):
    while i<len(a):
        if c[i]  in d:
            d.remove(c[i])
        else:
            print("It is a panagram")
            break
        i+=1
    else:    
        print('Anagram')
else:
    print('It is a panagram')

#print the first unique character from a given string.##apple--->a
a=input('enter:')
i=0
q=''
while i<len(a):
    if a[i] not in q:
        q+=a[i]
    i+=1
print(q[0])    

#print the first duplicate character from a given string. ##aabbcc--->a
a=input('enter:')
i=0
q=d=''
while i<len(a):
    if a[i]  not in q:
        q+=a[i]
    else:
        d+=a[i]
    i+=1
print(d[0])    
print(d[-1])'''


'''n=eval(input())

i=0
while i<len(n):
    if type(n[0])!=type(n[i]):
        print('heterogeneous')
        break
    i
    else:
        print('homogeneous')'''

    

    

    
    














          

    













































        
    
    

  
    



    
    
    






    
    




                    

 

  

                    
