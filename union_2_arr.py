#Find Union of Two Arrays
data1 = input("Enter first array elements : ")
arr1 = []
for x in data1.split():
    arr1.append(int(x))
data2 = input("Enter second array elements : ")
arr2 = []
for x in data2.split():
    arr2.append(int(x))
union_arr = []
for i in range(len(arr1)):
    current = arr1[i]
    is_present = False
    for x in union_arr:
        if x == current:
            is_present = True
            break
    if not is_present:
        union_arr.append(current)
for i in range(len(arr2)):
    current = arr2[i]
    is_present = False
    for x in union_arr:
        if x == current:
            is_present = True
            break
    if not is_present:
        union_arr.append(current)
print("Union of the two arrays is:", union_arr)