import math
arr = [8,2,5,1,9]
result = []

i = 0
while i < len(arr):
    power = int(math.pow(arr[i], 2))
    result.append(power)
    i += 1

print(f'Array: {arr}')
print(f'2nd power: {result}')
    

