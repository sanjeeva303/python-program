balance = 5000   # starting account balance
print("Welcome to ATM")
print("1. Check Balance")
print("2. Deposit Money")
print("3. Withdraw Money")
choice = int(input("Enter your choice (1-3): "))
if choice == 1:
    print("Your Current Balance is:", balance)

elif choice == 2:
    deposit = float(input("Enter amount to deposit: "))
    balance = balance + deposit
    print("Amount Deposited Successfully")
    print("Updated Balance:", balance)

elif choice == 3:
    withdraw = float(input("Enter amount to withdraw: "))
    if withdraw <= balance:
        balance = balance - withdraw
        print("Please collect your cash")
        print("Remaining Balance:", balance)
    else:
        print("Insufficient Balance")

else:
    print("Invalid Choice")