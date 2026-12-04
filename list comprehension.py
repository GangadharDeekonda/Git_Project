#print([i for i in range(1,11)])
#print([i*i for i in range (1,16)])
#print([i*3 for i in range (1,11)])
#print([i  for i in range(1,51) if i%2==0])
#print([q for q in range(1,50) if q&1==1])
#print([i*5 for i in  range(1,11)]) 
#msg="Python Programming"
#print([i for i in msg if i in 'AEIOUaeiou'])
#a=["Python", "Java", "Django", "SQL"]
#print([len(i) for i in a ])
#a=input('enter msg:')
#print(''.join([chr(ord(i)-32) for i in a if a.isalpha()]))
#a=["apple", "banana", "cherry", "mango"]
#print([i[0] for i in a])
#print([i for i in  range(1,100) if i%3==0])
#a=[10, 20, 30, 40, 50]
#print([-i for i in a])
#print([i for i in range(20,0,-1)])
#word="Programming"
#print([i for i in word if i not in "AEIOUaeiou"])
#a=["Python", "Django", "Java", "React"]
#print([i[-1] for i in a]) 
#a=[10, 60, 25, 80, 45, 90, 15]
#print([i for i in a if i>50])
#print([i*i for i in range(1,31) if i&1==0])
#print([i**3 for i in range(1,21) if i&1==1])
#print([i for i in range(1,151) if i%3==0 if i%5==0 ])
#a=[-10, 20, -30, 40, -50, 60]
#print([i for i in a if i>0])
#a=["Python", "Java", "SQL", "Django", "C"]
#print([(i,len(i)) for i in a if len(i)>4])
#a=["Python", "Java", "Programming", "Django", "Pandas"]
#print([i for i in a if i[0]=="P"])
#a=[-10, 20, -30, 40, -50]
#print([abs(i)for i in a ])
#print([i for i in range(1,101) if i&2==0 if i%3!=0 ])
#zx=["Python", "Java", "Django", "React", "SQL"]
#print([i for  i in zx if "a" in i]) 
#a=[1, 2, 3, 4, 5]
#print([(i,i*2) for i in a])
#a=["apple", "banana", "grape", "orange", "mango"]
#print([(i,len(i)) for i in a if len(i)==5])
#print([i*10 for i in range(1,6)])
#a=[1, 2, 3, 4, 5, 6, 7, 8]
#print(['Even' if i%2==0 else 'odd' for i in a])
#word="PyTHon ProGRAMming"
#print([i for i in word if i.isupper()])
'''
list1 = [1, 2, 3]
list2 = [4, 5, 6]
print([(i,j) for i in list1 for j in list2])
'''
#print([i for i in range(1,101) if i*i%4==0])
'''
a=[[1, 2], [3, 4], [5, 6]]
print([j for i in a for j in i])
'''
'''
a="ABC"
print([[i,j] for i in a for j in i'''
'''
a=[[1, 2, 3], [4, 5, 6], [7, 8, 9]]
print([j for i in a for j in i if j%2==0])
'''
print([i for i in range(2,51) if all(i%j!=0 for j in range(2,i))])























