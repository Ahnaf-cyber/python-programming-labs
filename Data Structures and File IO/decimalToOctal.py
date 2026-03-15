filename = input("Enter the filename: ")

try:
    with open(filename, 'r') as f:
      
        print("\n%-15s%-15s%-15s" % ("Name", "Hours Worked", "Wages Paid"))
        print("-" * 45)

        for line in f:
           
            if line.strip():
                parts = line.split()
             
                if len(parts) == 3:
                    name = parts[0]
                    wage = float(parts[1])
                    hours = int(parts[2])
                    
                    total_wage = wage * hours
                    
               
                    print("%-15s%-15d$%-14.2f" % (name, hours, total_wage))
except FileNotFoundError:
    print("Error: The file could not be found.")