hourly_wage = float(input("Enter the hourly wage: "))
regular_hours = float(input("Enter the total regular hours: "))
overtime_hours = float(input("Enter the total overtime hours: "))

# Calculate pay
regular_pay = hourly_wage * regular_hours
overtime_pay = overtime_hours * (hourly_wage * 1.5)
total_pay = regular_pay + overtime_pay

print("The employee's total weekly pay is: $" + str(round(total_pay, 2)))