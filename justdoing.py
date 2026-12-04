
#apple
'''a=input("entre:")
i=0
c=''
while i<len(a):
    if a[i] not in "aeiouAEIOU":
        c+=a[i]
    i+=1
print(c)'''

'''a=input("Enter:")
c=''
for i in range(len(a)):
    
    if a[i] not in "AEIOUaeiou":
        c+=a[i]
print(c) '''

'''def func(a,c=''):
    for i in range(len(a)):
        if a[i] not in "AEIOUaeiou":
            c+=a[i]
    return c        
print(func(input()))'''

'''def ruff(a,c=''):
    if len(a)==0:
        return c
    if a[0] not in "AEIOUaeiou":
            c=c+a[0]
    return ruff(a[1:],c)
print(ruff(input()))'''

'''n=int(input("Entre : "))
i=n
sum=0
while i>0:
    ld=i%10
    sum+=ld
    i//=10
print(sum)  '''
'''
n=int(input("Enter :"))
sum=0
for i in range(len(str(n))):
    ld=n%10
    sum+=ld
    n//=10
print(sum) '''

'''def sss(n):
    sum=0
    for i in range(len(str(n))):
        ld=n%10
        sum+=ld
        n//=10
    return sum
print(sss(int(input("Enter::"))))'''

'''def ree(n,sum=0):
    if n==0:
        return sum
    ld=n%10
    sum+=ld
    return ree(n//10,sum)
print(ree(int(input("ENtrre:"))))'''

'''a=int(input("Enter:"))
i=a
p=1
while i>0:
    ld=i%10
    p*=ld
    i//=10
print(p) '''

'''n=int(input("Enter:"))
p=1
for i in range(len(str(n))):
    ld=n%10
    p*=ld
    n//=10
print(p) '''

'''def func(a,p=1):
    for i in range(len(str(a))):
        ld=a%10
        p*=ld
        a//=10
    return p
print(func(int(input("Enter:"))))  '''

'''def func(a,p=1):
    if a==0:
        return p
    ld=a%10
    p*=ld
    return func(a//10,p)
print(func(int(input("Enter:"))))'''    






    