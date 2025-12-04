array = [2,3,2,5,8,1,9,8]
arr = []
for i in array:
    if array.count(i) == 1:
        arr.append(i)

print(f'Array: {array}')
print(f'Unique elements: {arr}')