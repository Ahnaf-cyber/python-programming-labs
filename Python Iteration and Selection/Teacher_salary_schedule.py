starting_salary = float(input("Enter the starting salary: $"))
percent_increase = float(input("Enter the annual % increase: "))
years = int(input("Enter the number of years in the schedule: "))


increase_factor = percent_increase / 100


print("\nYear    Salary")
print("----------------")

current_salary = starting_salary
for year in range(1, years + 1):
    print("%-7d $%.2f" % (year, current_salary))

    current_salary += current_salary * increase_factor