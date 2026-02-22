#Rotate Array to the Left by k Positions
input_str = input("Enter the array elements : ")
arr = []
for x in input_str.split():
    arr.append(int(x))
k = int(input("Enter number of positions to rotate : "))
n = len(arr)
k = k % n
left_part = []
for i in range(k, n):
    left_part.append(arr[i])
right_part = []
for i in range(0, k):
    right_part.append(arr[i])
rotated_arr = left_part + right_part
print("Rotated Array:", rotated_arr)