''''
a,b=list(map(int,input("Enter base and height: ").split()))
print("area of the triangle is",(a*b)//2)
'''
'''
a,b=list(map(int,input("Enter two numbers: ").split()))
if(1<=a<=5 and 5<=b<=50):  # (a>1 and a<5) and (b>5 and b<50)
    print("POWER  is",a**b)
else:
    print("invalid input")
'''
'''
n=int(input('Enter the number'))
list1=list(map(int,input().split())) [:n]
print(list1)

'''
a,b,c=list(map(int,input("Enter the sides: ").split()))
if (a**2)==(b**2)+(c**2) or (b**2)==(a**2)+(c**2) or (c**2)==(a**2)+(b**2):
    print("yes")
else:
    print("no")

'''
n=int(input())
list1=list(map(int,input().split())) [:n]
k=int(input())
for x in list1:
    if(x%k==0):
        print("eligible")
    else:
        print("0")

'''
'''
Str=input().split()
print(*Str[ : : -1])
'''

'''
n=int(input())
array=list(map(int,input().split())) [:n]
for i in range (0,n-1,2):
    array[i],array[i+1]=array[i+1],array[i]
print(*array)
'''


    



