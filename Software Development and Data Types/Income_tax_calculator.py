TAX_RATE = 0.20
STANDARD_DEDUCTION = 10000.0
DEPENDENT_DEDUCTION = 3000.0

gross_income = float(input("Enter the gross income: "))
num_dependents = int(input("Enter the number of dependents: "))

taxable_income = gross_income - STANDARD_DEDUCTION - \
                 (DEPENDENT_DEDUCTION * num_dependents)


income_tax = taxable_income * TAX_RATE


print("The income tax is $" + str(round(income_tax, 2)))