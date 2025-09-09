'''
def strong(n):
    sum=0
    while n>0:
        prod=1
        r=n%10
        
        for i in range(1,r+1):
            prod=prod*i
        sum=sum+prod
        n=n//10
    return sum
n=int(input('Enter a number: '))

if (n==strong(n)):
    print('Strong number')
else:
    print('Not Strong')
'''

def tech(n):
    
    r=n%100
    n=n//100
    sum=r+n
    square=sum**2
    return square

    
n=int(input())
if (n==tech(n)):
    print('Tech number')
else:
    print('Non tech')