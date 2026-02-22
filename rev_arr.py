#Reverse an Array
arr = input("Enter elements of the array : ")
new_arr = []
for x in arr.split():
    new_arr.append(int(x))
n = len(new_arr)
for i in range(n // 2):
    temp = new_arr[i]
    new_arr[i] = new_arr[n - 1 - i]
    new_arr[n - 1 - i] = temp
print("Reversed array is:", new_arr)