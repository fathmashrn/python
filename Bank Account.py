# Bank Account Management System 

def deposit(balance):    
    amount = float(input("Enter deposit amount: ")) 
    if amount > 0: 
        balance = balance + amount 
        print("Amount deposited successfully") 
    else: 
        print("Invalid amount") 
    return balance 
  
def withdraw(balance): 
    amount = float(input("Enter withdrawal amount: ")) 
    if amount <= 0: 
        print("Invalid amount") 
    elif balance - amount >= 1000: 
        balance = balance - amount 
        print("Withdrawal successful") 
    else: 
        print("Insufficient balance or minimum balance required") 
    return balance 
  
def check_balance(balance): 
    print("Current Balance:", balance) 
  
def display_details(name, acc_no, balance): 
    print("\n----- ACCOUNT DETAILS -----") 
    print("Account Holder:", name) 
    print("Account Number:", acc_no) 
    print("Final Balance:", balance) 
  
name = input("Enter Account Holder Name: ") 
acc_no = input("Enter Account Number: ") 
balance = float(input("Enter Initial Balance: ")) 

while True:
  print("1.deposit")
  print("2.withdraw")
  print("3.check balance")
  print("4.display details")
  print("5.exit")
  choice = int(input("Enter your choice: "))

  if choice == 1:
    balance = deposit(balance)
  elif choice == 2:
    balance = withdraw(balance)
  elif choice == 3:
    check_balance(balance)
  elif choice == 4:
    display_details(name, acc_no, balance)
  elif choice == 5:
    print("Exiting the program.")
    break
  else:
    print("Invalid choice")
