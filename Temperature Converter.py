temp=int(input("Enter the temperature: "))
print("click 1 for converting celsius to fahrenheit" )
print("click 2 for converting fahrenheit to celsius")
n=int(input())
celsius=0
fahrenheit=0
def c_to_f(temp):
        celsius=(temp-32)*(5/9)
        return celsius


def f_to_c(temp):
        fahrenheit=(temp*(9/5)+(32))
        return fahrenheit
if(n==1):
        print("Celcius to fahrenheit is",f_to_c(temp),"F")
elif(n==2):
        print("fahrenheit to Celcius  is",c_to_f(temp),"C")

else:
        print("Invalid input")

