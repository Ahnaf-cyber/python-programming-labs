from functools import reduce

def calculate_average(filename):
    try:
        with open(filename, 'r') as f:
            data = f.read().split()
            if not data:
                return 0
            numbers = list(map(float, data))
            total_sum = reduce(lambda x, y: x + y, numbers)
            return total_sum / len(numbers)
    except FileNotFoundError:
        print("File not found.")
        return None

file_to_open = input("Enter the filename: ")
result = calculate_average(file_to_open)
if result is not None:
    print("The average is:", result)