arr = [-15,8,-31,47,-2,19]

min = arr[0]
max = arr[0]

for n in arr:
    if n < min:
        min = n

    if n > max:
        max = n
print(f'Array: {arr}')
print(f'Min number: {min}')
print(f'Max number {max}')

