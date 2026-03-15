def sum_range(lower, upper):
    result = 0
    while lower <= upper:
        result += lower
        lower += 1
    return result

print(sum_range(1, 5))
print(sum_range(10, 20))