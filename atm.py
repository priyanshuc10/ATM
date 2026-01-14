amount = 0
with open( "./amount.txt", "r") as myfile:
    amount = int(myfile.read()) 

print(""" Choose an Option
      1: Deposit 
      2: Withdraw
      3: Balance
      4: Exit
""")
user =  int(input("Enter a key:"))


if user == 1 : 
    money = int(input("enter a amount: "))
    amount =  amount + money
    print(f"Money is credited, Ur available balance is {amount}")

if user == 2 :
    money = int(input("Enter a amount: "))
    if money > amount :
        print("Insuficiant balance")
    else:
         amount =  amount - money
         print(f"money is debited, ur available balance is {amount}")
         

if user == 3 :
    print(amount)

with open("./amount.txt","w") as myfile:
    myfile.write(str(amount))
