def second_largest(arr):
    largest = None
    second = None
    for x in arr:
        if largest is None or x > largest:
            second = largest
            largest = x
        elif second is None or (x > second and x != largest):
            second = x
    return second

def diff_min_max(arr):
    min = arr[0]
    max = arr[0]
    for i in arr:
        if i < min:
            min = i
        if i > max:
            max = i
    return max - min

def median(arr):
    a = arr[:]
    n = len(a)
    for i in range(n):
        for j in range(0, n - i - 1):
            if a[j] > a[j + 1]:
                a[j], a[j + 1] = a[j + 1], a[j]
    mid = n // 2

    if n % 2 == 1:     
        return a[mid]
    else:              
        return (a[mid - 1] + a[mid]) / 2
    
def min_and_max(arr):
    min = arr[0]
    max = arr[0]
    for i in arr:
        if i < min:
            min = i
        if i > max:
            max = i
    return [min,max]

def to_string_with_minus(arr):
    s = ""
    for i in range(len(arr)):
        s += str(arr[i])
        if i < len(arr) - 1:
            s += "-"
    return s

numbers = [7, 3, 8, 5, 2]

print("Numbers: 7,3,8,5,2")
print("Second largest number:", second_largest(numbers))
print("Median:", median(numbers))

mn, mx = min_and_max(numbers)
print("Smallest and largest number:", f"{mn},{mx}")

print("Numbers as a string:", to_string_with_minus(numbers))