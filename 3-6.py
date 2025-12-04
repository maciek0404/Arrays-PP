arr = [15, 8, 31, 47, 2, 19]

sum = 0
i = 0

while i < len(arr):
    sum += arr[i]
    avg = sum / len(arr)
    i += 1

print(avg)