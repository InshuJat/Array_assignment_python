#Move All Zeros to the End
user_data = input("Enter elements of the array : ")
arr = []
for x in user_data.split():
    arr.append(int(x))
new_arr = []
for i in range(len(arr)):
    if arr[i] != 0:
        new_arr.append(arr[i])
zeros_count = len(arr) - len(new_arr)
for i in range(zeros_count):
    new_arr.append(0)
print("Array after moving zeros to the end:", new_arr)