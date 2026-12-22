correct_pin =123
balance = 50.0
requested_amount = 0.0


pin = int(input("Eneter your pin: "))

if pin == correct_pin:
    requested_amount = float(input("Enter the amount: "))
    if requested_amount <= balance:
        balance-= requested_amount
        print(f"Withdrawal successful! Remaining balance: {balance}")
    else:
        print("Amount of your balance isn't enough.")
else:
    print("Incorrect PIN. Access Denied.")


