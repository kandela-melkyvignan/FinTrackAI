

#FinTrack AI -My First Expense Calculator
expenses = []

for i in range(3):
    name = input("Enter expense name: ")
    amount = float(input("Enter Expense amount: "))

    expenses.append((name, amount))

total = 0 

print("\nYour Expenses")

for name, amount in expenses:
    print(name, ":" , amount)
    total = total + amount
    print("latest total:", total)

print("===============================")
print("Total Expenses: ", total)

