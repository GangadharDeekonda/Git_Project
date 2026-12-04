#count the occerrence of each character in a string
'''a=input()
d={}
i=0
while i<len(a):
    ch=a[i]
    if ch in d:
        d[ch]+=1
    else:
        d[ch]=1
    i+=1
print(d)  '''

#Store 5 Numbers in a List
'''num=[]
i=1
while i<=5:
    numbers=int(input("enter:"))
    num+=[numbers]

    i+=1
print(num)'''

#factors of given number
'''n=int(input("enter:"))
i=1
while i<=n:
    if n%i==0:
        print(i, end=' ')
    i+=1'''
'''
digits=[]
i=1
while i<=5:
    user=int(input())
    digits+=[user]
    i+=1
print(digits)

dog=()
i=1
while i<=5:
    jap=input("enter sunb:")

    dog+=(jap,)
    i+=1
print(dog)   '''

'''20. Store 5 Unique Course Names in a Set.
course=set()
i=1
while i<=5:
    cn=input("enter coursename:")
    course=course|{cn}
    i+=1
print(course)

17. Store 10 Unique Numbers in a Set.
number=set()
i=1
while i<=5:
    user=int(input("enter number:"))
    number=number|{user}
    i+=1
print(number)    

    
22. Store Student Name and Marks in Dictionary.
d={}
i=1
while i<=5:
    name=input("enter name:")
    score=int(input("enter score:"))
    d[name]=score
    i+=1
print(d) 


#37. Store 5 Employee Details as Nested List.
n=int(input("enter:"))
d=[]
i=1
while i<=n:
    emp=input("enter name:")
    emp_id=input("enter id:")
    salary=int(input("enter salary:"))
    d+=[emp, emp_id, salary]
    i+=1
print(d) 


a=input("enter:").split()
d={}
i=0
while i<len(a):
    j=0
    u=""
    while j<len(a[i]):
        if a[i][j] in "aeiou":
            u+=a[i][j]
        j+=1
    d[a[i]]=u
    i+=1
print(d) 

a=input().split()
i=0
d={}
while i<len(a):
    d[a[i]]=a[i][::-1]
    i+=1
print(d) 

a=input().split()
b=a[::-1]
i=0
d={}
while i<len(a):
    d[a[i]]=b[i]
    i+=1
print(d) 

a=input().split()
d={}
i=0
while i<len(a):
    if len(a[i])&1==0:
        d[a[i]]="even"
    else:
        d[a[i]]="odd"    
    i+=1
print(d) 


a=input().split()
i=0
d={}
while i<len(a):
    j=0
    u=""
    w=""
    while j<len(a[i]):
        if a[i][j] not in u:
            u+=a[i][j]
        else:
            w+=a[i][j]
        j+=1    
    d[a[i]]=u
    i+=1
print(d) 


n=eval(input())
t=[]
i=0                     #[1,2,3,4]----[2,3,4,1]
while i<len(n):
    if i!=0:
        t+=[n[i]]
    i+=1
t+=[n[0]]
print(t)

n=eval(input())
i=-1                              #[1,2,3,4]
                                  #[4, 2, 3, 4, 1]
t=[]
while i<len(n):
    if i!=0:
        t+=[n[i]]
    i+=1
t+=[n[0]]
print(t)  


a=input()
i=0
l=len(a)-1
s=''
while i<len(a):
    if i == 0 or i == l:
        s+=a[i]
    i+=1
print(s) '''

'''
a=input()
i=0
count=0
while i<len(a):
    if a[i] in "aeiou":
        count+=1
    i+=1
print(count) '''   

'''a=int(input())
i=a
s=0
p=1
while i>0:
    ld=i%10
    s+=ld
    p*=ld
    i//=10
if s==p:
    print('spy number')
else:
    print("not spy number")        
    '''
'''a=int(input())
i=a
rev=0
while i>0:
    ld=i%10
    rev=rev*10+ld
    i//=10
print(rev)    
    '''
'''a=int(input())
i=a
rev=0
while i>0:
    ld=i%10
    rev=rev*10+ld
    i//=10
if rev==a:
    print("palindrome") 
else:
    print("not palindrome")'''
'''
a=int(input())
i=a
s=0
while i>0:
    ld=i%10
    fact=1
    while ld>0:
        fact*=ld
        ld-=1
    s+=fact
    i//=10
if s==a:
    print("strong number")
else:
    print("Not a strong number") '''
'''
n=int(input())
a=b=n
i=a
l=0
while i>0:
    l=l+1
    i//=10
s=0
while a>0:
    ld=a%10
    s+=ld**l
    a//=10
if n==s:
    print('armstrong number')
else:
    print("not") ''' 
'''
n=int(input())
n=abs(n)
i=n
rev=0
while i>0:
    ld=i%10
    rev=rev*10+ld
    i//=10
if n>0:
    print(rev)   
else:
    print(-rev)  '''
'''
a=int(input())
i=-(a//2)
while i<=(a//2):
    print(i,end=' ')
    i+=1 '''


'''s=0
while b>0:
    ld=b%10
    s+=ld
    b//=10
if n+c==s-n-c:
    print('xylem number')
else:
    print("pholem number")   '''

'''n=int(input())
e=n**2
s=0
while e>0:
    ld=e%10
    s+=ld
    e//=10
if n==s:
    print('neon')
else:
    print("not neon") '''

'''a=int(input())
i=a
s=0
while i>0:
    ld=i%10
    s+=ld
    i//=10
if a%s==0:
    print("harshed number") 
else:
    print("not niven")'''
'''
a=int(input())
i=a
c=0
while i>0:
    la=a**2
    c+=la
    i//=10
if c%10==n:
    print("automorphic number")
else:
    print("not")  '''
'''
n=int(input())
a=0
b=1
print(a,end=' ')
c=0
i=0
while i<n-1:
    print(b,end=' ')
    c=a
    a=b
    b=c+a
    i+=1
print(b)   '''

'''n=int(input())
i=0
a=n
while n>0:
    ld=a%10
    if ld==0:
        i+=1
    a//=10
if n!=0:
    print("duck number")
else:
    print("not") '''

'''n=int(input())
q=n+1
r=int(q**0.5)
if r*r==q:
    print("sunny number")
else:
    print("not")'''

'''n=int(input())
i=n
while True:
    a=0
    while i>0:
        ld=i%10
        a+=ld**2
        i//=10
if a==1:
    print("happy number")
    break
else:
    i=a
    if a<10:
        print("unhappy number")
        break

#find sum of all the digits present in a given integer
a=int(input('enter:'))
a=abs(a)
sum=0
i=a
while i>0:
    ld=i%10
    sum+=ld
    i//=10
print(sum)

#find product of all the digits present in a given integer
a=int(input('enter:'))
a=abs(a)
p=1
i=a
while i>0:
    ld=i%10
    p*=ld
    i//=10
print(p)

#revrse interger
a=int(input('enter:'))   #12345
n=abs(a)
i=n
rev=0
while i>0:               #12345>0:
    ld=i%10               #ld=5---4--3--2--1
    rev=rev*10+ld         #rev=54321
    i//=10                #i//=10====remove the last digit like 12345--1234--123--12-1
if a>0:
    print(rev)
else:
    print(-rev)    


#palindrome
a=int(input("enter:"))              #121
n=abs(a)                             #121
rev=0
i=n                                  #121 >0:
while i>0:                            #ld=1--2-1
    ld=i%10
    rev=rev*10+ld                     #rev==121
    i//=10                            #i=1--2--1
if a>0:                               #121>0:                        
    rev=rev                            #rev=121
else:
    rev=-rev                            #rev=-121
if a==rev:
    print(f'{a} it is palindrome',rev)
else:
    print('not palindrome') 

#check given number is prime number or not #divisible by 1 and itself
a=int(input("enter:"))           #3
i=a 
if a<2:                          #3<2
    print("not a prime number")
else:
    i=2                           #i=2,,,2+1=i=3
    f=0                            #f=0
    while i<a:                     #2<3:
        if a%i==0:                 #3%2==0--but rema1,,,rem=00
            f+=1
        i+=1
if f==0:
    print('prime numbner')             #prime number
else:
    print('not a prime number') 

####second method###
a=int(input("enter:"))           #3
i=a 
if a<2:                          #3<2
    print("not a prime number")
else:
    i=2                           #i=2,,,2+1=i=3
    f=0                            #f=0
    while i<a:                     #2<3:
        if a%i==0:
            print('not a prime number')#3%2==0--but rema1,,,rem=00
            
        i+=1
    else:
        print('prime numbner')             #prime number


#Factorial of given number
n=int(input('Enter:'))
i=n
fact=1
while i>0:
    fact=fact*i
    i-=1
print(fact)    


#count total number of integers present in agiven interger
n=int(input('enter:'))
i=n
count=0
while i>0:
    ld=i%10
    count+=1
    i//=10
print(count)  


# second largest number
a=int(input('enter:'))
l=0
sec=0
while a>0:
    ld=a%10
    if ld>l:
        sec=l
        l=ld
    elif ld>sec and ld!=l:
        sec=ld
    a//=10
print(sec)  



#fibnocci
n=int(input("enter:"))
a=0
b=1
i=n
while i>0:
    print(a,end=" ")
    a,b=b, a+b
    i-=1

    
#Enter a string: apple
#{'a': 1, 'p': 2, 'l': 1, 'e': 1}

s=input('enter a string: ')
d={}
i=0
while i<len(s):
    ch=s[i]
    if ch in d:
        d[ch]+=1
    else:
        d[ch]=1
    i+=1
print(d)

#for loop
a=input('enter:')
b={}
for s in a:
    if s in b:
        b[s]+=1
    else:
        b[s]=1
print(b)   

#xylem or phloem number

n=int(input("enter:"))
a=b=n
s=0
c=n%10
while n>10:
    n//=10
while b>0:
    ld=b%10
    s+=ld
    b//=10
if n+c==s-n-c:
    print("xylem number")
else:
    print("phloem number") 

#check given number is neon or not
n=int(input("enter:"))   
e=n**2
s=0
while e>0:
    ld=e%10
    s+=ld
    e//=10
if n==s:
    print('neon number')
else:
    print('not neon number')   

#perfect number
n=int(input('enter:'))
d=n-1
s=0
i=d
while i>0:
    if n%i==0:
        s+=i
    i-=1
if n==s:
    print("YES")
else:
    print("NO") 
#second method
n=int(input("enter:"))
i=1
s=0
while i<n:
    if n%i==0:
        s+=i
    i+=1
if n==s:
    print("perfect number")
else:
    print("not") 

# *** WHILE LOOP + TUPLE DATATYPE ****
#============================================
#1.Accept elements separated by space and store them in a tuple. Create a tuple containing the square of each element.   
a=input('enter a values :').split(' ')
t=()
i=0
while i<len(a):
    t+=((int(a[i]))**2,)
    i+=1
print(t)  

#2
a=input('enter:').split()
t=()
i=0
while i<len(a):
    if int(a[i])%2==0:
        t+=(int(a[i]),)
    i+=1
print(t)

a=input('enter:').split()
i=0
t=()
while i<len(a):
    if int(a[i])%2==1:
        t+=(int(a[i]),)
    i+=1
print(t)    

a=input("enter:").split()
t=()
i=0
while i<len(a):
    if int(a[i])<50:
        t+=(int(a[i])*3,)
    i+=1
print(t)   

a=input('enter:').split()
i=0
t=()
while i<len(a):
    t+=(abs(int(a[i])),)
    i+=1
print(t)    

a=input('enter:').split()
count=0
t=()
i=0
while i<len(a):
    if int(a[i])%2==0:
        t+=int(a[i]),
        count+=1
    i+=1
print(t, 'count of t even numbers:',count) '''

'''7. Accept elements separated by space and create a tuple containing the absolute value of each element.
a=input('enter:').split()
t=()
i=0
while i<len(a):
    t+=(abs(int(a[i])),)
    i+=1
print(t)'''


#check given strings are anagram or panagram
#Anagram --->All the character of one string should be present in another string irresective of order
#apple--->eppla
a=input('enter a fruit:')
b=input('enter a car:')
if len(a)==len(b):
    for i in a:
        if i  not in b:
            print('panagram')
            break
        else:
            b=b.replace(i,'',1)
    else:
        print('anagram')
else:
    print('panagram')




        
    


    




    
    


    


    
    
    


    

    
    

    
      
        



      
      
      
    





          





    

        
            
        


    






























        

