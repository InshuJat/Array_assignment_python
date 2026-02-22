#Find Equilibrium Index: Find an index such that sum of elements on left = sum on right
input_str = input("Enter the array elements : ")
arr = []
for x in input_str.split():
    arr.append(int(x))
total_sum = 0
for x in arr:
    total_sum += x
left_sum = 0
equilibrium_index = -1
for i in range(len(arr)):
    right_sum = total_sum - left_sum - arr[i]
    if left_sum == right_sum:
        equilibrium_index = i
        break
    left_sum += arr[i]
if equilibrium_index != -1:
    print("Equilibrium Index is:", equilibrium_index)
    print("Element at index is:", arr[equilibrium_index])
else:
    print("No Equilibrium Index found.")