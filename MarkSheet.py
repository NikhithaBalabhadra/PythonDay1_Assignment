mark1=int(input('Enter the mark1:'))
mark2=int(input('Enter the mark2:'))
mark3=int(input('Enter the mark3:'))
total=mark1+mark2+mark3
print("your mark total is ",total)
if total>250:
    print("First Grade")
elif total>200:
    print("Second Grade")
elif total>150:
    print("Third Grade")
else:
    print("Fail")
    