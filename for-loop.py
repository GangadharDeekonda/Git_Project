# ***for loop***
#1)from a given list, find all the svdt (store in other list)
'''a=eval(input('enter:'))

sum=0
for i in a:
    if type(i) in [int,float,complex,bool]:
        
        sum+=i
print(sum)      

#2.toggle
a=input('enter:')
t=''
for q in a:
    if 'a'<=q<='z':
        t+=chr(ord(q)-32)
    elif 'A'<=q<='Z':
        t+=chr(ord(q)+32)
    else:
        t+=q
print(t)   

#4.include extract only alphabets from a string
a=input('enter:')
t=''
for q in a:
    if 'A'<=q<='z':
        t+=q
print(t) 

#5.convert a string into tuple without typecasting
#enter:apple
#('a', 'p', 'p', 'l', 'e')

a=input('enter:')
t=()
for q in a:
    t+=(q,)
print(t)    

#6.enter:apple
#aple

a=input('enter:')
t=''
for i in a:
    if i not in t:
        t+=i
print(t) 

#7.Remove the last occurance from a given string
a=input('enter:')
last=a[-1]
t=''
for i in a:
    if i!=last:
        t+=i
print(t)       
    
#8.Remove the first occurance from a given string        
a=input('enter:')
first=a[0]
t=''
for i in a:
    if i!=first:
        t+=i
print(t)       
        
#9.Remove the middle occurance of a given string when length is odd
a=input('enter:')
if len(a)%2==1:
    middle=a[len(a)//2]
t=''
for i in a:
    if i!=middle:
        t+=i
print(t)        


#10.find sum of ascii value of all the characters present in a given message
a=input('enter:')
sum=0
for i in a:
    if 'A'<=a<='z':
        sum+=ord(i)
print(sum)   

#11.find product of ascii value of all the characters present in a given message
a=input('enter:')
p=1
for i in a:
    if 'A'<=a<='z':
        p*=ord(i)
print(p)  

#12.from a message,collect all the vowels and consonants sepeartely
#(duplicates not allowed)
a=input('enter:')
v=''
c=''
s=''
for i in a:
    if i in 'AEIOUaeiou' and i not in v:
        v+=i
    elif i not in 'AEIOUaeiou' and i not in c :
        c+=i
    else:
        s+=i
    
print(v)
print(c)  

#13.find product of all the integers and add the total with all the floating point present in a list
n=eval(input())
p=1
for i in n:
    if type==int:
        p*=i
for i in n:
    if type(i)==float:
        p+=i
print(p)       

# check given list is homogeneous or heterogenous
n=eval(input())
count=0
for i in n:
    if type(n[0])!=type(i):
        print('heterogenous')
        break
else:
    print('homogeous')
    break
    
#14.Reverse a list
a=eval(input('enter:'))   
rev=[]
for i in a:
    rev=[i]+rev
print(rev) 

#15.enter:apple is a fruit
#fruit a is apple

n=input('enter:').split()
t=''
for q in n:
    t=q+' '+t
print(t)       

#without split function-

a='apple is a fruit'
lst=[]
rev=''
for i in a:
    if i!=' ':
        rev+=i
    else:
        lst.append(rev)
        rev=''
lst.append(rev)        
print(lst)    '''

'''enter:'apple is a red and sweet fruit'
['is', 'red', 'sweet', "'apple", 'a', 'and', "fruit'"]
a=input('enter:').split()
odd=lst[1::2]
even=lst[::2]
print(odd + even) '''

#enter:apple is a red and sweet fruit
#['si', 'der', 'teews', 'apple', 'a', 'and', 'fruit']
'''a=input('enter:').split()
even=a[::2]
odd=a[1::2]
z=[]
for i in odd:
    b=i[::-1]
    z+=[b]
print(z+even)    '''

''':apple is a red and sweet fruit
['is', 'red', 'sweet', 'elppa', 'a', 'dna', 'tiurf']
a=input('enter:').split()
even=a[::2]
odd=a[1::2]
z=[]
for i in even:
    b=i[::-1]
    z+=[b]
print(odd+z)  '''

''':apple is a red and sweet fruit
['si', 'der', 'teews', 'elppa', 'a', 'dna', 'tiurf']
a=input('enter:').split()
z=[]
for i in a:
    b=i[::-1]
    z+=[b]
even=z[::2]
odd=z[1::2]
print(odd+even) 

a=input('enter:').split()
z=[]
odd=a[1::2]
for i in a:
    b=odd[::-1]
k    z+=b
print(z+odd)

#:appple is a fruit
#{'appple': 'elpppa', 'is': 'si', 'a': 'a', 'fruit': 'tiurf'}
a=input('enter:').split()
d={}
s=''
for q in a:
    d[q]=q[::-1]
print(d)    

#a 72 b 78 c 77 f 99
#{'a': '72', 'b': '78', 'c': '77', 'f': '99'}
s=input().split()
d={}
for i in range(0,len(s),2):
    d[s[i]]=s[i+1]
print(d)   

#apple is fruit
#{'apple': 'a', 'is': 'i', 'fruit': 'f'}
a=input().split()
d={}
i=0
while i<len(a):
    d[a[i]]=a[i][-1]
    i+=1
print(d) 

##:1 2 3 4 4 5
##{'1': 1, '2': 4, '3': 9, '4': 16, '5': 25}
a=input('enter:').split()
i=0
d={}
while i<len(a):
    d[a[i]]= int(a[i])**2
    i+=1
print(d)


apple is a red fruit
{'apple': 'APPLE', 'is': 'IS', 'a': 'A', 'red': 'RED', 'fruit': 'FRUIT'}
a=input().split()
d={}
for word in a:
    s=""
    for ch in word:
        if 'a'<=ch<='z':
            s+=chr(ord(ch)-32)
        else:
            s+=ch
    d[word]=s
print(d)    

APPLE ID ADDKD 
{'APPLE': 'apple', 'ID': 'id', 'ADDKD': 'addkd'}

a=input().split()
d={}
for word in a:
    s=''
    for ch in word:
        if 'A'<=ch<='Z':
            s+=chr(ord(ch)+32)
        else:
             s+=ch
    d[word]=s
print(d)    


#q 123 44 sd
#['q', '123', '44', 'sd']
#167

a=input().split()
print(a)
s=0
for q in a:
    if '-9999'<=q<='9999':
        s+= int(q)
print(s)

##
a=input()
s=0
for q in a:
    if '0'<=q<='9':
        s+=int(q)
print(s)  '''

   
##
'''
1 
1 2 
1 2 3 
1 2 3 4 
1 2 3 4 5 
1 2 3 4 5 6   
for x in range(6):
    for y in range(x+1):
        print(y+1,end=' ')
    print() '''

##
'''
1 
2 2 
3 3 3 
4 4 4 4 
5 5 5 5 5 
6 6 6 6 6 6
for x in range(6):
    for y in range(x+1):
        print(x+1,end=' ')
    print()    '''

##
'''
* 
* * 
* * * 
* * * * 
* * * * * 
* * * * * *
for x in range(6):
    for y in range(x+1):
        print("*",end=' ')
    print() '''
##
'''

     * 
    * * 
   * * * 
  * * * * 
 * * * * *

n=6
for x in range(n):
    print(end=' '*(n-x))
    for y in range(x+1):
          print('*',end=' ')
    print() '''     

#
'''
      *
     **
    ***
   ****
  *****
 ******

n=6
for x in range(n):
    print(end=' '*(n-x))
    for y in range(x+1):
          print('*',end='')
    print()  '''
##
'''
A 
A B 
A B C 
A B C D 
A B C D E 
A B C D E F

n=6
for x in range(n):
    for y in range(x+1):
        print(chr(65+y),end=' ')
    print()    '''
##
'''
******
******
******
******
******
******
n=6
for x in range(n):
    for y in range(n):
          print('*',end='')
    print() '''
##
'''
* * * * * 
*       * 
*       * 
*       * 
* * * * *
n=5
for x in range(n):
    if x==0 or x==n-1:
        for y in range(n):
            print('*',end=' ')
        print()
    else:
        for y in range(n):
            if y==0 or y==n-1:
                print('*',end=' ')
            else:
                print(end='  ')
        
        print()        '''

##
'''

      * 
     * * 
    *   * 
   *     * 
  *       * 
 * * * * * *
n=6
for x in range(n):
    print(end=' '*(n-x))
    if x==0 or x==n-1:
        for y in range(x+1):
              print('*',end=' ')
        print()      
    else:
        for y in range(x+1):
            if y==0 or y==x:
                print('*',end=' ')
            else:
                print(end='  ')
        print()'''
'''
for i in range(1,6):
    print("1"*i)
'''
'''
n=6
for i in range(n):
    print("*"*i)
'''
'''
n=5
for i in range(n):
    print(end=' '*(n-i))
    for j in range(i+1):
        print("1",end='')
    print()
'''
'''
n=5
i=0
while i<=5:
    j=0
    while j<=i:
        print('*',end=' ')
        j+=1
    print()   
    i+=1
    
print()
   
'''
'''  *
    **
   ***
  ****
 *****
******
n=int(input('enter:'))
i=0
while i<=n:
    print(end=' '*(n-i))
    j=0
    while j<=i:
        print('*',end='')
        j+=1
    print()    
    i+=1          
  '''
'''
* * * * * 
      *   
    *     
  *       
* * * * *
n=5
for  x in range(n):
    if x==0 or x==n-1:
        for y in range(n):
            print('*',end=' ')
        print()
    else:
        for y in range(n):
            if y==(n-x-1):
                print('*',end=' ')
            else:
                print(end='  ')
        print()    

'''
#apple is a red fruit
#['si', 'der', 'elppa', 'a', 'tiurf']
'''
a=input().split()
l=[]
for i in a:
    l+=[i[::-1]]

even=l[::2]
odd=l[1::2]
print(odd+even)
 '''

    
'''    
a = input().split()
l = []
for i in a:
    l.append(i[::-1])
result = []
for i in range(1, len(l), 2):
    result.append(l[i])
for i in range(0, len(l), 2):
    result.append(l[i])
print(result)
    
    
for i in range(1,6):
    print(i,end=' ')
   
'''
#Enter:20
#0 2 4 6 8 10 12 14 16 18 20 22 24 26 28 30 32 34 36 38
'''
a=int(input('Enter:'))
for i in range(0,2*a,2):
    print(i,end=' ')

'''
#Enter:4
#8 6 4 2 0
'''
a=int(input('Enter:'))
for i in range(2*a,-1,-2):
    print(i,end=' ')
#Enter:4
#8 6 4 2 0 
a=int(input())
for i in range(1,2*a,2):
    print(i,end=' ')

#4
#7 5 3 1
a=int(input())
for i in range(2*a-1,0,-2):
    print(i,end=' ')

####
ENter:5
5 x 1 = 5
5 x 2 = 10
5 x 3 = 15
5 x 4 = 20
5 x 5 = 25
5 x 6 = 30
5 x 7 = 35
5 x 8 = 40
5 x 9 = 45
5 x 10 = 50

n=int(input('ENter:'))
for i in range(1,11):
    print(f'{n} x {i} = {n*i}')


#Find all the index positions where SVDT is present in given tuple
a=eval(input('enter:'))
for i in range(len(a)):
    if type (a[i]) in [int,float,complex,bool]:
        print(i)

##Find all the index positions where SVDT is  not present in given tuple
a=eval(input('enter:'))
for i in range(len(a)):
    if type (a[i]) not in [int,float,complex,bool]:
        print(i)


#Find the sum of all the index positions where even number is present in a given list

a=eval(input('Enter:'))
sum=0
for i in range(len(a)):
    if type(a[i])==int and a[i]%2==0:
        sum+=i
print(sum)        
    

#Find sum of all the index position where a integer is present and is divisible by 3 or find sum of values which are float from a list.
n=eval(input(9'enter:'))
sum=0
for i in range(len(n)):
    if type(n[i])==int and n[i]%3==0:
        sum+=i
    elif type(n[i])==float:
        sum+=n[i]
print(sum)        
 
#Find of sum of Ascii value of a vowel with its index position in a given string.

a=input('enter:')
sum=0
for i in range(len(a)):
    if a[i] in 'AEIOUaeiou':
        sum+=ord(a[i])+i
        
print(sum)        


#prime or not
q=int(input())
if q<2:
    print("Not a Prime Number")
else:
    for i in range(2,q):
        
        if q%i==0:
            print(" Not a Prime Number")
            
            break
    else:
        print("prime")



##a=[1, 2, 3, 4, 3, 2, 4]
a=input()
res=[]
for i in a:
    
    if eval(i) not in res:
        
        res+=[int(i)]
    
    
print(res)

'''
'''
#wAP to check given collection is homogeneous or heteregeneous collection
n=eval(input())
for i in range(len(n)):
    if type(n[0])!=type(n[i]):
        print("Heterogeneous")
        break
else:
    print("Homogeneous")

'''
'''
#56. Write a program to find the first perfect number in a given range.

a=int(input('Enter:'))
sum=0
for i in range(1,a):
    if a%i==0:
        sum+=i
if sum==a:
    print(" perfect number")
else:
    print(" not aperfect number")
    
#57. Write a program to check whether all characters in a string are unique

a=input('enter:')
t=''
for i in range(len(a)):
    if a[i] not in t:
        t+=a[i]
if a==t:
    print("unique")
else:
    print("not unique")

 
#58. Write a program to find the first number divisible by both 7 and 11.
a=int(input())
for i in range(a):
    if i%7==0 and i%11==0:
        print(i)
          
'''        
#59.Write a program to search for a username in a list of usernames.    
    


# PATTERN PROGRAMMMING
# =======================
##   1-DIMENSIONAL
# -------------------


#1.pattern in the form of column
'''
n=int(input())
i=0
while i<n:
    print('*')
    i+=1
    
--for loop ---

n=int(input())
for i in range(n):
    print('*')
 

#2.Pattern in the form of row
n=int(input())
i=0
while i<n:
    print('*',end=' ')
    i+=1
    
--for loop--

n=int(input())
for i in range(n):
    print('*',end=' ')


#3.print numbers starting from 1 to n in the form of column
n=int(input())
i=1
while i<n:
    print(i)
    i+=1

n=int(input())
for i in range(1,n):
    print(i)

#4.print numbers starting from 1 to n in the form of row
n=int(input())
i=1
while i<n:
    print(i,end=' ')
    i+=1
    
--for loop--

n=int(input())
for i in range(1,n+1):
    print(i,end=' ')

#5.print the numbers 5 to n+5 in the form of column
n=int(input())
i=5
while i<n+5:
    print(i)
    i+=1
    
--for loop--

n=int(input('enter:'))
for i in range(5,n+5):
    print(i)
    

#6. print A B C D E in the form of colum
n=input()
i=65
while i<=69:
    print(chr(i))
    i+=1
    
--for loop--

for i in range(65,70):
    print(chr(i))

#7. print Z Y X W V U in the form of row
i=90
while i>84:
    print(chr(i),end=' ')
    i-=1
    
--for loop--

for i in range(90,84,-1):
    print(chr(i),end=' ')


#8.print Z * Y * X * W * V * U in the form of row
i=90
while i>84:
    print(chr(i),end=' ')
    if i>85:
        print('*',end=' ')
    i-=1
    
#second method

i=90
while i>84:
    print(chr(i),end=' ')
    if i==85:
        break
    print('*',end=' ')
    i-=1
    
--- for loop--

for i in range(90,84,-1):
    print(chr(i),end=' ')
    if i==85:
        break
    print('*',end=' ')

#9.print uppercase alphabets from Z to A by using ASCII values
n=int(input())
if 65<=n<=90:
    i=90
    while i>=n:
        print(chr(i),end=' ')
        i-=1
else:
    print(f'{n} not contains any uppercase alphabet')
    
--for loop--

n=int(input('enter:'))
for i in range(90,n-1,-1):
    print(chr(i),end=' ')
       
   



a = [1,13, 12,24,2,55,76,46, 3, 4, 55, 66]
for x in a[:]:
    if x % 2== 0:
        a.remove(x)
print(a)

a=[0,1,2,3,40,0,1,378,0,0]
j=0
for  i in range(len(a)):
    if a[i] != 0:
        a[j],a[i]=a[i],a[j]
        j+=1
print(a)        
        

#10..enter:66
#Z + Y + X + W + V + U + T + S + R + Q + P + O + N + M + L + K + J + I + H + G + F + E + D + C + B 

n=int(input())
for i in range(90,n-1,-1):
    print(chr(i),end=' ')
    if i==n:
        break
    else:
        print("+",end=" ")
        
'''    

# 2-DIMENSIONAL
# -----------------
'''
11 12 13 14 15 
21 22 23 24 25 
31 32 33 34 35 
41 42 43 44 45 
51 52 53 54 55

i=1
while i<=5:
    j=1
    while j<=5:
        print(i,j,sep='',end=' ')         #sep====multiple values
        j+=1                              #end====multiple lines
    print()
    i+=1
    
--- for loop--

for i in range(1,6):
    for j in range(1,6):
        print(i,j,sep='',end=' ')
    print()    



#1.BASE PATTERN
n=int(input('enter:'))
for i in range(1,n+1):
    for j in range(1,n+1):
        print(i,j,sep='',end=' ')
    print()    
'''
'''
enter:9
!* !* !* !* !* !* !* !* !* 
!* !* !* !* !* !* !* !* !* 
!* !* !* !* !* !* !* !* !* 
!* !* !* !* !* !* !* !* !* 
!* !* !* !* !* !* !* !* !* 
!* !* !* !* !* !* !* !* !* 
!* !* !* !* !* !* !* !* !* 
!* !* !* !* !* !* !* !* !* 
!* !* !* !* !* !* !* !* !*

n=int(input('enter:'))
for i in range(1,n+1):
    for j in range(1,n+1):
        print('!','*',sep='',end=' ')
    print() 

#2.print base pattern as *
enter:6                             i=1 j=1 *
* * * * * * 
* * * * * * 
* * * * * * 
* * * * * * 
* * * * * * 
* * * * * *

n=int(input('enter:'))
for i in range(1,n+1):
    for j in range(1,n+1):
        print('*',sep='',end=' ')
    print()


#3.print Hallow square from a base pattern as *
enter:4
* * * * 
*     * 
*     * 
* * * *

n=int(input('enter:'))
for i in range(1,n+1):
    for j in range(1,n+1):
        if i==1 or j==1 or i==n or j==n:               #i==1,first row.....j==1,first column --->i==n, last row.....j==n. last column
            print('*',sep='',end=' ')
        else:
            print(' ',end=' ')
    print()
    
#3.print Hallow square from a base pattern as A
enter:6
A A A A A A 
A         A 
A         A 
A         A 
A         A 
A A A A A A

n=int(input('enter:'))
for i in range(1,n+1):
    for j in range(1,n+1):
        if i==1 or j==1 or j==n or i==n:
            print("A",sep='',end=' ')
        else:
            print(' ',end=' ')
    print() 


#4.print Hallow square from a base pattern where pattern should be it's column number
enter:5
1 2 3 4 5 
1       5 
1       5 
1       5 
1 2 3 4 5

n=int(input('enter:'))
for i in range(1,n+1):
    for j in range(1,n+1):
        if i==1 or j==1 or j==n or i==n:
            print(j,sep='',end=' ')
        else:
            print(' ',end=' ')
    print()       

#5.print Hallow square from a base pattern where pattern should be it's row number
enter:6
1 1 1 1 1 1 
2         2 
3         3 
4         4 
5         5 
6 6 6 6 6 6

n=int(input('enter:'))
for i in range(1,n+1):
    for j in range(1,n+1):
        if i==1 or j==1 or j==n or i==n:
            print(i,sep='',end=' ')
        else:
            print(' ',end=' ')
    print()

#6.print Hallow square from a base pattern where pattern should be sum of row and column numbers.
enter:5
2 3 4 5 6 
3       7 
4       8 
5       9 
6 7 8 9 10

n=int(input('enter:'))
for i in range(1,n+1):
    for j in range(1,n+1):
        if i==1 or j==1 or j==n or i==n:
            print(i+j,sep='',end=' ')
        else:
            print(' ',end=' ')
    print()

#7.print HALLOw square from base pattern where pattern should be column number with alphabet B
enter:6
1B 2B 3B 4B 5B 6B 
1B             6B 
1B             6B 
1B             6B 
1B             6B 
1B 2B 3B 4B 5B 6B
n=int(input('enter:'))
for i in range(1,n+1):
    for j in range(1,n+1):
        if i==1 or j==1 or j==n or i==n:
            print(j,'B',sep='',end=' ')
        else:
            print('  ',end=' ')
    print()

#8.write a program HALLOW square where each row should represent differentr alphabet
enter:9
A A A A A A A A A 
B               B 
C               C 
D               D 
E               E 
F               F 
G               G 
H               H 
I I I I I I I I I

n=int(input('enter:'))
for i in range(1,n+1):
    for j in range(1,n+1):
        if i==1 or j==1 or j==n or i==n:
            print(chr(i+64),sep='',end=' ')
        else:
            print(' ',end=' ')
    print()

#9.write a program HALLOW square where each column should represent differentr alphabet
enter:9
A B C D E F G H I 
A               I 
A               I 
A               I 
A               I 
A               I 
A               I 
A               I 
A B C D E F G H I 

n=int(input('enter:'))
for i in range(1,n+1):
    for j in range(1,n+1):
        if i==1 or j==1 or j==n or i==n:
            print(chr(j+64),sep='',end=' ')
        else:
            print(' ',end=' ')
    print()
'''

'''a=int(input("enter:"))
for i in range(1,a+1):
    for j in range(1,a+1):
        if i==1 or j==1 or i==a or j==a:
            print(str(i*j).center(4," "),end='')
        else:
            print('   ',end=' ')
    print()  '''

'''n=int(input('enter:'))
vowels='aeiouAEIOU'
for i in range(1,n+1):
    for j in range(1,n+1):
        if i==1 or j==1 or j==n or i==n:
            print(vowels[j-1].center(2," "),end=' ')
        else:
            print('  ',end=' ')
    print()
    print()
'''

'''n=int(input('enter:'))
for i in range(1,n+1):
    for j in range(1,n+1):
        if i==1 or i==n or j==1 or j==n:
            print(str(j**3).center(4," "),end=' ')
        else:
            print('    ',end=' ')
    print()
 
#19. Print a hollow square where the border contains the first letter of the user's name.

n=input()
for i in range(len(n)):
    for j in range(len(n)):
        if i==0 or i==len(n)-1 or j==0 or j==len(n)-1:
            print(n[0],end=' ')
        else:
            print(' ',end=' ')
    print()        
    
'''    
        




'''
n = int(input())

for i in range(n):
    for j in range(n):
        if i == 0 or i == n - 1 or j == 0 or j == n - 1:
            if (i + j) % 2 == 0:
                print('X', end=' ')
            else:
                print('O', end=' ')
        else:
            print(' ', end=' ')
    print()

'''
# 3-DIMENSIONAL
# ---------------
'''
#1.right angle triangle hallow
enter:6
*           
* *         
*   *       
*     *     
*       *   
* * * * * *

n=int(input('enter:'))
for i in range(1,n+1):
    for j in range(1,n+1):
        if  j==1 or i==n or i==j:
            print('*',sep='',end=' ')
        else:
            print(' ',end=' ')
    print()        

#2. hallow inverted right angle traingle
* * * * * * * * 
  *           * 
    *         * 
      *       * 
        *     * 
          *   * 
            * * 
              * 

n=int(input('enter:'))
for i in range(1,n+1):
    for j in range(1,n+1):
        if  i==1 or j==n or j==i:
            print('*',sep='',end=' ')
        else:
            print(' ',end=' ')
    print()
#3.morrored right angled triangle
enter:9
* * * * * * * * * 
*             *   
*           *     
*         *       
*       *         
*     *           
*   *             
* *               
*

n=int(input('enter:'))
for i in range(1,n+1):
    for j in range(1,n+1):
        if  i==1 or j==1 or i+j==n+1:
            print('*',sep='',end=' ')
        else:
            print(' ',end=' ')
    print()

#4.
enter:6
          * 
        * * 
      *   * 
    *     * 
  *       * 
* * * * * *
n=int(input('enter:'))
for i in range(1,n+1):
    for j in range(1,n+1):
        if  j==n or i==n or i+j==n+1:
            print('*',sep='',end=' ')
        else:
            print(' ',end=' ')
    print()

#Hallow  hour glass pattern
enter:8
* * * * * * * * 
  *         *   
    *     *     
      * *       
      * *       
    *     *     
  *         *   
* * * * * * * * 
n=int(input('enter:'))
for i in range(1,n+1):
    for j in range(1,n+1):
        if  i==1 or i==n or i+j==n+1 or i==j:
            print('*',sep='',end=' ')
        else:
            print(' ',end=' ')
    print()


#5.Hour hallow glass pattern
enter:8
* * * * * * * * 
  * * * * * *   
    * * * *     
      * *       
      * *       
    *     *     
  *         *   
* * * * * * * * 

n=int(input('enter:'))
for i in range(1,n+1):
    for j in range(1,n+1):
        if  i==1  or i==n or i+j==n+1 or i==j:
            print('*',sep='',end=' ')
        elif i<j and i+j<=n+1:
            print('*',sep='',end=' ')
        else:
            print(' ',end=' ')
    print()


#6.Inverted hour glasss hallow
enter:8
* * * * * * * * 
  *         *   
    *     *     
      * *       
      * *       
    * * * *     
  * * * * * *   
* * * * * * * *
n=int(input('enter:'))
for i in range(1,n+1):
    for j in range(1,n+1):
        if  i==1  or i==n or i+j==n+1 or i==j:
            print('*',sep='',end=' ')
        elif j<i and i+j>=n+1:
            print('*',sep='',end=' ')
        else:
            print(' ',end=' ')
    print()


#6.complete hour glass
* * * * * * * * 
  * * * * * *   
    * * * *     
      * *       
      * *       
    * * * *     
  * * * * * *   
* * * * * * * *
n=int(input('enter:'))
for i in range(1,n+1):
    for j in range(1,n+1):
        if  i==1  or i==n or i+j==n+1 or i==j:
            print('*',sep='',end=' ')
        elif (j<i  and i+j>=n+1) or (i<j and i+j<=n+1) :
            print('*',sep='',end=' ')
        else:
            print(' ',end=' ')
    print()

#7. butterfly pattren
enter:12
*                     * 
* *                 * * 
*   *             *   * 
*     *         *     * 
*       *     *       * 
*         * *         * 
*         * *         * 
*       *     *       * 
*     *         *     * 
*   *             *   * 
* *                 * * 
*                     *
n=int(input('enter:'))
for i in range(1,n+1):
    for j in range(1,n+1):
        if j==1 or j==n or j==i or i+j==n+1:
            print('*',sep='',end=' ')
        else:
            print(' ',end=' ')
    print()        
                
#8. butterfly complete pattern
enter:10
*                 * 
* *             * * 
* * *         * * * 
* * * *     * * * * 
* * * * * * * * * * 
* * * * * * * * * * 
* * * *     * * * * 
* * *         * * * 
* *             * * 
*                 *


n=int(input('enter:'))
for i in range(1,n+1):
    for j in range(1,n+1):
        if  j==1  or j==n or i+j==n+1 or i==j:
            print('*',sep='',end=' ')
        elif (j>i  and i+j>=n+1) or (j<i and i+j<=n+1) :
            print('*',sep='',end=' ')
        else:
            print(' ',end=' ')
    print()
'''
#9. clock -wise fan (n-odd)
# clock-wise fan (n-odd)
'''
n = int(input())
for i in range(1,n+1):
    for j in range(1,n+1):
        if i >= j and i <= (n+1)//2:
            print('*', sep='', end=' ')
        elif j >= (n+1) // 2 and i+j <= n+1:
            print('*', sep='', end=' ')
        elif i>=(n+1)//2 and i<=j:
            print('*', sep='', end=' ')
        elif j<=(n+1)//2 and i+j>=n+1:
            print('*', sep='', end=' ')
        else:
            print(' ', end=' ')
    print()
'''
# first quadrant
'''
n = int(input())
print('FIRST QUADRANT')
for i in range(1,n+1):
    for j in range(1,n+1):
        if i <= (n+1)//2 and j <= (n+1)//2:
            print('*', sep='', end=' ')
        else:
            print(' ', end=' ')
    print()
print('SECOND QUADRANT')
for i in range(1,n+1):
    for j in range(1,n+1):
        if i <= (n+1)//2 and j >= (n+1)//2:
            print('*', sep='', end=' ')
        else:
            print(' ', end=' ')
    print()
print('THIRD QUADRANT')
for i in range(1,n+1):
    for j in range(1,n+1):
        if i >= (n+1)//2 and j >= (n+1)//2:
            print('*', sep='', end=' ')
        else:
            print(' ', end=' ')
    print()
print('FOURTH QUADRANT')
for i in range(1,n+1):
    for j in range(1,n+1):
        if i >= (n+1)//2 and j <= (n+1)//2:
            print('*', sep='', end=' ')
        else:
            print(' ', end=' ')
    print()
'''

# ALPHABETS
# B
'''
n = int(input())
for i in range(1,n+1):
    for j in range(1,n+1):
        if (i==1 and j==n) or (i==n and j==n):
            print(' ', end=' ')
        elif (i==(n+1)//2 and j==n):
            print(' ', end=' ')
        elif j==1 or i==1 or i==n or i==(n+1)//2 or j==n:
            print('*', end=' ')
        else:
            print(' ', end=' ')
    print()

# BCDEFHIJLMNOPSTUWXZ
#AGKQRVY
enter:6
  * * * * * 
*           
*   * * * * 
*         * 
*         * 
  * * * *


n=int(input('enter:'))
for i in range(1,n+1):
    for j in range(1,n+1):
        if (i==1 and j==1) or (j==n and i==n) or (j==1 and  i==n):
            print(' ',end=' ')
        elif i==1 or  i==n  or j==1  or (j==n and i>=(n+1)//2):
            print('*', end=' ')
        elif (i==(n+1)//2 and  j>=(n+1)//2):
            print('*',end=' ')
        else:
            print(' ',end=' ')
    print()        

enter:8
  * * * * * * * 
*               
*               
*               
*               
*               
*               
  * * * * * * * 
n=int(input('enter:'))
for i in range(1,n+1):
    for j in range(1,n+1):
        if (i==1 and j==1) or (i==n and j==1):
            print(' ',end=' ')
        elif i==1 or j==1 or i==n:
            print('*',end=' ')
        else:
            print(' ',end=' ')
    print()         

enter:8
* * * * * * *   
*             * 
*             * 
*             * 
*             * 
*             * 
*             * 
* * * * * * *   
n=int(input('enter:'))
for i in range(1,n+1):
    for j in range(1,n+1):
        if (i==1 and j==n) or (i==n and j==n):
            print(' ',end=' ')
        elif i==1 or j==1 or i==n or j==n:
            print('*',end=' ')
        else:
            print(' ',end=' ')
    print()

enter:8
* * * * * * *   
*             * 
*             * 
* * * * * * *   
*             * 
*             * 
*             * 
* * * * * * *   
n=int(input('enter:'))
for i in range(1,n+1):
    for j in range(1,n+1):
        if (i==1 and j==n) or (i==n and j==n) or (i==(n+1)//2 and j==n) :
            print(' ',end=' ')
        elif i==1 or j==1 or i==n or j==n  or i==(n+1)//2:
            print('*',end=' ')
        else:
            print(' ',end=' ')
    print()

enter:5
* * * * * 
*         
* * * * * 
*         
* * * * *
n=int(input('enter:'))
for i in range(1,n+1):
    for j in range(1,n+1):
        
        if i==1 or j==1 or i==n or i==(n+1)//2:
            print('*',end=' ')
        else:
            print(' ',end=' ')
    print()

enter:7
* * * * * * * 
*             
*             
* * * *       
*             
*             
* 
n=int(input('enter:'))
for i in range(1,n+1):
    for j in range(1,n+1):
        
        if i==1 or j==1 or (i==(n+1)//2 and j<=(n+1)//2):
            print('*',end=' ')
        else:
            print(' ',end=' ')
    print()

enter:7
*           * 
*           * 
*           * 
* * * * * * * 
*           * 
*           * 
*           *
n=int(input('enter:'))
for i in range(1,n+1):
    for j in range(1,n+1):
        if j==1 or j==n or i==(n+1)//2 :
            print('*',end=' ')
        else:
            print(' ',end=' ')
    print()

enter:8
*               
*               
*               
*               
*               
*               
*               
* * * * * * * *
n=int(input('enter:'))
for i in range(1,n+1):
    for j in range(1,n+1):
        if j==1 or i==n  :
            print('*',end=' ')
        else:
            print(' ',end=' ')
    print()

enter:5
*       * 
*       * 
*       * 
*       * 
  * * *   
n=int(input('enter:'))
for i in range(1,n+1):
    for j in range(1,n+1):
        if (i==n and j==1) or (i==n and j==n):
            print(' ', end=' ')
        
        elif j==1 or i==n or j==n  :
            print('*',end=' ')
        else:
            print(' ',end=' ')
    print()

enter:7
* * * * * * * 
      *       
      *       
      *       
      *       
      *       
* * * * * * *
n=int(input('enter:'))
for i in range(1,n+1):
    for j in range(1,n+1):
       
        if i==1 or i==n  or j==(n+1)//2 :
            print('*',end=' ')
        else:
            print(' ',end=' ')
    print()

enter:7
* * * * * * * 
          *   
        *     
      *       
    *         
  *           
* * * * * * *
n=int(input('enter:'))
for i in range(1,n+1):
    for j in range(1,n+1):
       if i==1 or i==n  or i+j==n+1 :
            print('*',end=' ')
       else:
            print(' ',end=' ')
    print()

enter:7
*           * 
  *       *   
    *   *     
      *       
    *   *     
  *       *   
*           *
n=int(input('enter:'))
for i in range(1,n+1):
    for j in range(1,n+1):
       
        if  j==i or i+j==n+1:
            print('*',end=' ')
        else:
            print(' ',end=' ')
    print()

enter:7
@           @ 
  @       @   
    @   @     
      @       
      @       
      @       
      @
n=int(input('enter:'))
for i in range(1,n+1):
    for j in range(1,n+1):
        if (j==i and i<=(n+1)//2) or (i+j==n+1 and i<=(n+1)//2) or (j==(n+1)//2 and i>(n+1)//2 ) :
            print('@',end=' ')
        else:
            print(' ',end=' ')
    print()

enter:7
* * * * * * * 
*             
*             
* * * * * * * 
            * 
            * 
* * * * * * *
n=int(input('enter:'))
for i in range(1,n+1):
    for j in range(1,n+1):
       
        if i==1 or i==n  or i==(n+1)//2:
            print('*',end=' ')
        elif (j==1 and i<=(n+1)//2) or (j==n and i>=(n+1)//2):
            print('*',end=' ')
        else:
            print(' ',end=' ')
    print()    

#A
        *         
      *   *       
    * * * * *     
  *           *   
*               *
n=int(input())
for  i in range(1,n+1):
    for j in range(1,2*n):
        if i+j==n+1 or j-i==n-1 or (i==(n+1)//2 and j>=(n+1)//2 and j<=n+n//2)  :
            print('*',end=' ')
        else:
            print(' ', end=' ')
    print()
    
#--second method
n=int(input())
for  i in range(1,n+1):
    for j in range(1,2*n):
        if (i==(n+1)//2 and i+j>2*n):
            print(' ',end=' ')
        elif (i==(n+1)//2 and j>=(n+1)//2):
            print('*',end=' ')
        elif i+j==n+1 or j-i==n-1:
            print('*',end=' ')
        else:
            print(' ', end=' ')
    print()

Enter:5
*       * 
* *   * * 
*   *   * 
*       * 
*       *
n=int(input('Enter:'))
for i in range(1,n+1):
    for j in range(1,n+1):
        if (j==i and j<=(n+1)//2) or (i+j==n+1 and i<=(n+1)//2):
            print('*',end=' ')
        elif j==1 or j==n :
            print('*',end=' ')
        else:
            print(' ',end=' ')
    print()        

Enter:7
*           * 
*           * 
*           * 
*     *     * 
*   *   *   * 
* *       * * 
*           *
n=int(input('Enter:'))
for i in range(1,n+1):
    for j in range(1,n+1):
        if (j==i and j>=(n+1)//2) or (i+j==n+1 and i>=(n+1)//2):
            print('*',end=' ')
        elif j==1 or j==n :
            print('*',end=' ')
        else:
            print(' ',end=' ')
    print()

Enter:7
* * * *       
*     *       
*     *       
* * * *       
*             
*             
*             


n=int(input('Enter:'))
for i in range(1,n+1):
    for j in range(1,n+1):
        if (j==(n+1)//2 and i==(n+1)//2 and i<=1):
            print(' ',end=' ')
        if j==1 or (i==1 and j<=(n+1)//2) or (j==(n+1)//2 and i<=(n+1)/2) or (i==(n+1)//2 and j<=(n+1)//2):
            print('*',end=' ')
        else:
            print(' ',end=' ')
    print()

ENter:4
  * *   
*     * 
*     * 
  * *   
'''

n=int(input('ENter:'))
for i in range(1,n+1):
    for j in range(1,n+1):
        if i==n and j==n:
            print('*', end=' ')
        elif i==1 or j==1 or j==n or i==n:
            print(' ', end=' ')
        elif (i==1 and j==1) or (i==1 and j==n) or (i==n and j==1) or (j==n and i==n):
            print(' ',end=' ')
        elif i==2 or j==2 or j==n-1 or i==n-1 or (i==j and j>=(n+1)//2):
            print('*',end=' ')
    
        else:
            print(' ',end=' ')
    print()        
