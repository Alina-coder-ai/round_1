
name = input("Enter your namre: ")
print("Welcome to the ATM project", name)
current_amount = int(input("Enter your current amount: "))
deposit_amount = int(input("Enter your deposit amount: "))
total_amount = current_amount + deposit_amount
print("Your total amount is: ", total_amount)
withdraw_amount = int(input("Enter your withdraw amount: "))
remaining_amount = total_amount - withdraw_amount
print("Your remaining amount is: ", remaining_amount)