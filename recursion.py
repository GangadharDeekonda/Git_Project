#check given the vowels from a message is planidrome or not
def pal(n,i=0 ,vowel=''):
    if i>=len(n):
        if vowel==vowel[::-1]:
            return 'palindrome'
        else:
            return 'not palindrome'
    elif n[i] in 'AEIOUaeiou':
            vowel+=n[i]
    return pal(n,vowel,i+1)        
print(pal(input('enter:')))

#=================================== 

'''def check(n):
    if n>0:
        return "positive"
    else:
        return "Negative"
print(check(int(input('enter number:' ))))'''

'''def factorial(n):
    if n==1:
        return 1
    return n*factorial(n-1)
print(factorial(int(input('entyer number: '))))'''

'''1. Print numbers from 1 to N
def number(n):
    if n==0:
        return 
    print(n)
    number(n-1) 
number(int(input('enter number: '))) ''' 

'''2. Print numbers from N to 1
def number(n):
    if n==0:
        return
    number(n-1) 
    print(n)
     
number(int(input('enter number: ')))'''

'''3. Sum of first N natural numbers
def number(n):
    if n==0:
        return 0
    return n+number(n-1)
print(number(int(input("enter a number: "))))'''

'''4. Factorial of a number'''
'''def fact(n):
    if n==0 or n==1:
        return 1
    return n*fact(n-1)
print(fact(6))'''

'''5. Print even numbers from 1 to N
def even(n):
    if n==0:
        return
    even(n-1)
    if n%2==0:
        print(n)
even(10)''' 
'''6. Print odd numbers from 1 to N
def odd(n):
    if n==0:
        return 
    odd(n-1)
    if n%2!=0:
        print(n)
odd(10)      '''

'''7. Find power of a number
def power(a,b):
    if b==0:
        return 1
    return a*power(a,b-1)
print(power(2,3))'''

'''8. Find sum of even numbers from 1 to N'''
'''def even_sum(n):
    if n==0:
        return 0
    if n%2==0:
        return n+even_sum(n-1)
    return even_sum(n-1)
print(even_sum(6))'''

'''9. Find sum of odd numbers from 1 to N
def odd_sum(n):
    if n==0:
        return 0
    if n%2!=0:
        return n+odd_sum(n-1)
    return odd_sum(n-1)
print(odd_sum(6)) '''

'''10. Count numbers from N to 1
def count(n):
    if n==0:
        return 0
    return 1+ count(n-1)
print(count(6))'''

'''
11. Write a recursive function to find the sum of digits of 456.
def last(n,sum=0):
    if n==0:
        return sum
    ld=n%10
    sum+=ld
   
    return last(n//10,sum)
print(last(456))'''

'''12. Reverse the number 1234 using recursion.
def reverse(n,rev=0):
    if n==0:
        return rev
    ld=n%10
    rev=rev*10+ld
    return reverse(n//10,rev)
print(reverse(12345)) '''

'''13. Check whether 121 is a palindrome using recursion.
def reverse(n,rev=0):
    if n==0:
        return rev
    ld=n%10
    rev=rev*10+ld
    return reverse(n//10,rev)
def pal(n):
    return n==reverse(n) 
print(pal(1221)) '''

'''14.Find the product of digits using recursion.
def pro(n,p=1):
    if n==0:
        return p
    ld=n%10
    p*=ld
    return pro(n//10,p)
print(pro(1234))'''

'''15.Count the number of digits in a given number using recursion
def count(n,c=0):
    if n==0:
        return c
    ld=n%10
    c+=1
    return count(n//10,c)
print(count(45678)) '''

'''16.Write a recursive function to check whether a number is prime.
def prime(n,i=2):
    if n<=1:
        return False
    if i==n:
        return True
    if n%i==0:
        return False
    return prime(n,i+1)
print(prime(7)) '''
    
