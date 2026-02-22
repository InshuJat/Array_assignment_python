#Check if Two Arrays Are Equal
data1 = input("Enter first array elements : ")
arr1 = []
for x in data1.split():
    arr1.append(int(x))
data2 = input("Enter second array elements : ")
arr2 = []
for x in data2.split():
    arr2.append(int(x))
if len(arr1) != len(arr2):
    is_equal = False
else:
    temp1 = []
    for x in arr1: temp1.append(x)
    temp2 = []
    for x in arr2: temp2.append(x)
    temp1.sort()
    temp2.sort()
    is_equal = True
    for i in range(len(temp1)):
        if temp1[i] != temp2[i]:
            is_equal = False
            break
if is_equal:
    print("The two arrays are equal.")
else:
    print("The two arrays are not equal.")