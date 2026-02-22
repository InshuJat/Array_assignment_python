#Rotate Array by k Positions
user_data = input("Enter elements of the array : ")
arr = []
for x in user_data.split():
    arr.append(int(x))
k = int(input("Enter how many positions to rotate (k): "))
n = len(arr)
if n > 0:
    k = k % n
    new_arr = [0] * n
    for i in range(n):
        new_index = i + k
        if new_index >= n:
            new_index = new_index - n
        new_arr[new_index] = arr[i]
    print("Array after right rotation:", new_arr)
else:
    print("Array is empty.")