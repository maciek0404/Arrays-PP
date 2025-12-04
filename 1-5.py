arr = [1,2,3,4,5] 
print('Array', arr)
arr[0] = arr[0] - 1
print('Array', arr)
last_index = len(arr) - 1 
arr[last_index] = arr[last_index] + 4
print('Array', arr)
mid_index = len(arr) // 2
arr[mid_index] = arr[mid_index] * 2
print("Array", arr)