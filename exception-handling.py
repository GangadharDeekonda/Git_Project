'''SPECIFIED EXCEPTIONAL HANDLING
===================================

try:
    a=int(input('enter a number:'))
    b=int(input('enter a number: '))
    print(a+c)
except NameError:
    print('hey user.....,give valid variable')
except ValueError:
    print('hey useless user give value')    

finally:
    print("Program excution successfully") '''

'''GENERIC EXCEPTIONAL HANDLING
===================================

try:
    a=int(input('enter a number:'))
    b=int(input('enter a number:'))
    print(a+c)
except Exception as e :
    print(f'hey user, this contains an error {e} ')
else:
    print('Hey no errors')
finally:
    print("program complted")        
'''

'''DEFAULT EXCEPTIONAL HANDLLING
====================================
try :
    i=1
    while i<=10:
        print(i)
except:
    print('hey user , this contains an error')
else:
    print("hey no errors , i am developer now")
finally:
    print("program completed")  ''' 



'''try :
    i=1
    while i<=10:
        print(i)
except Exception:
    print('hey user , this contains an error')
else:
    print("hey no errors , i am developer now")
finally:
    print("program completed")      
    '''
'''PRIME NUMBER
==============
try:
    n=int(input())
    for i in range(2,(n//2)+1):   # n**0.5+1
        if n%i==0:
            print('it is not a prime number')
            break
        else:
            print('prime number')
except:
    print('hey user an error occurs')
else:
    print("No error")
finally:
    print('program complted') '''                      

'''try:
    n=int(input())
    for i in range(2,n):  
        if n%i==0:
            print('it is not a prime number')
            break
        else:
            print('prime number')
except:
    print('hey user an error occurs')
else:
    print("No error")
finally:
    print('program complted')'''

    








             


