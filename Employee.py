employId=int(input("Enter employee Id: "))
employName=input("Enter employee Name: ")
employJobRole=input("Enter employee Job Role: ")
employGrossSalary=int(input("Enter employee Gross Salary: "))
deductions=0.05*employGrossSalary
netSalary=employGrossSalary-deductions
if(employGrossSalary>100000):
    print("Employ has 10 years of exerience")
elif(employGrossSalary>75000):
    print("Employ has 7 years of exerience")
elif(employGrossSalary>50000):
    print("Employ has 5 years of exerience")
elif(employGrossSalary>35000):
    print("Employ has 21 years of exerience")
print("Net Salary after the deductions is :",netSalary)


