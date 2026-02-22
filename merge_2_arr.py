#Merge Two Sorted Arrays
data1 = input("Enter first sorted array elements : ")
arr1 = []
for x in data1.split():
    arr1.append(int(x))
data2 = input("Enter second sorted array elements : ")
arr2 = []
for x in data2.split():
    arr2.append(int(x))
new_arr = []
i = 0  
j = 0  
while i < len(arr1) and j < len(arr2):
    if arr1[i] < arr2[j]:
        new_arr.append(arr1[i])
        i = i + 1
    else:
        new_arr.append(arr2[j])
        j = j + 1
while i < len(arr1):
    new_arr.append(arr1[i])
    i = i + 1
while j < len(arr2):
    new_arr.append(arr2[j])
    j = j + 1
print("Merged Sorted Array:", new_arr)