def bubblesort(array):
    n = len(array)
    
    for i in range(n):
        
        for j in range(0, n - i - 1):
            
            if array[j] > array[j + 1]:
                array[j], array[j + 1] = array[j + 1], array[j]
                
    return array

tablica_1 = [12, 5, 18, 1, 99, 24]
tablica_2 = [1, 2, 3, 5, 4]
tablica_3 = [-5, -1, -10, 0, -2]

print(f"Tablica 1: {bubblesort(tablica_1)}")
print(f"Tablica 2: {bubblesort(tablica_2)}")
print(f"Tablica 3: {bubblesort(tablica_3)}")