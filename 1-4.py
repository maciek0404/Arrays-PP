###
# Prints some array elements
#
arr = [2, 3, 7, 5, 4]

print(arr)
print('Number of elements', len(arr))
print('First value', arr[0])
print('Second value', arr[1])
print('Last value', len(arr) - 1)
print('Last but one value', len(arr) - 2)
print('Sum of first and last value', arr[0] + len(arr) - 1)
print('Midlle value', sum(arr) / len(arr))
print('All values:', end=' ') 
for number in arr:
    print(number, end=' ')