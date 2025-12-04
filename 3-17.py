krotka = (50,20,40,50,30,50)
value = 50
count = 0
for i in krotka:
    if i == value:
        count += 1

print(f'Tuple: {krotka}')
print(f'Value: {value}')
print(f'Number of occurrences: {count}')