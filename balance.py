name=input("Enter customer name:")
balance=float(input("Enter initiai balance:"))
deposite=float(input("Enter deposite amount:"))
balance=balance+deposite
number=input("Enter customer PAN number:")
withdraw=float(input("Enter withdraw amount:"))
if withdraw<=balance:
    balance=balance-withdraw
else:
     print("Insufficient balance")
print("customer name:",name)
print("update balance:",balance)  
print("customer PAN number:",number)     
    