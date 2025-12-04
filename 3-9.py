def compare(arr1, arr2):
    array = []
    for i in arr1:
        array.append(i)
    
    if array == arr2:
        return True
    else:
        return False




arr1 = ["water","book","sky"]
arr2 = ["water","book","sky"]
print(compare(arr1,arr2))
arr3 = [True,False] 
arr4 = [True,False,True]
print(compare(arr3,arr4))
arr5 = [5,3,1]
arr6 = [5,3,1]
print(compare(arr5,arr6))
arr7 = [3,2,1]
arr8 = [3,2]
print(compare(arr7,arr8))