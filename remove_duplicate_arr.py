#Remove Duplicates from Array
user_data = input("Enter elements of the array : ")
arr = []
for x in user_data.split():
    arr.append(int(x))
new_arr = []
for i in range(len(arr)):
    current_value = arr[i]
    already_exists = False
    for x in new_arr:
        if x == current_value:
            already_exists = True
            break
    if already_exists == False:
        new_arr.append(current_value)
print("Array after removing duplicates:", new_arr)