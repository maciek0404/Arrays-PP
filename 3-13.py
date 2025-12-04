def occur(number,array):
    for element in array:
        if element == number:
            return True
    return False
   
array = [15, 38, 7, 23, 14]
number = int(input('Enter number in array: '))

print("Array:", *array)

if occur(number, array):
    print(f"Result: number {number} appears in the array")
else:
    print(f"Result: number {number} does not appear in the array")