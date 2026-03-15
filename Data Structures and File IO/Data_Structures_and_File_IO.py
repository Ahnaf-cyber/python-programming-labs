import os
import sys

script_dir = os.path.dirname(os.path.abspath(__file__))

filename = input("Enter the filename: ").strip('"')

full_path = os.path.join(script_dir, filename)

try:
    with open(full_path, 'r') as f:
        print("\n%-20s%-15s%-15s" % ("Name", "Hours Worked", "Wages Paid"))
        print("-" * 50)
        
        for line in f:
            parts = line.split()
            if len(parts) >= 3:
                hours = int(parts[-1])
                wage = float(parts[-2])
                name = " ".join(parts[:-2])
                total_wage = wage * hours
                print("%-20s%-15d$%-14.2f" % (name, hours, total_wage))
                
except FileNotFoundError:
    print(f"Error: Could not find '{filename}' at {full_path}")