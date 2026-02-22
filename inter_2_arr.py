#Find Intersection of Two Arrays
data1 = input("Enter first array elements : ")
arr1 = []
for x in data1.split():
    arr1.append(int(x))
data2 = input("Enter second array elements : ")
arr2 = []
for x in data2.split():
    arr2.append(int(x))
intersection_arr = []
for i in range(len(arr1)):
    current_element = arr1[i]
    found_in_second = False
    for j in range(len(arr2)):
        if arr2[j] == current_element:
            found_in_second = True
            break
    if found_in_second:
        already_added = False
        for k in range(len(intersection_arr)):
            if intersection_arr[k] == current_element:
                already_added = True
                break       
        if not already_added:
            intersection_arr.append(current_element)
print("Intersection of the two arrays is:", intersection_arr)