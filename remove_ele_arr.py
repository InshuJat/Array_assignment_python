#Remove given Element from Array
user_data = input("Enter elements of the array : ")
arr = []
for x in user_data.split():
    arr.append(int(x))
to_remove = int(input("Enter the element want to remove: "))
new_arr = []
for i in range(len(arr)):
    if arr[i] != to_remove:
        new_arr.append(arr[i])
print("Array after removing the element:", new_arr)