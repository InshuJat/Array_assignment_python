#Maximum Sum Subarray (Kadane's Algorithm)
input_str = input("Enter the array elements : ")
arr = []
for x in input_str.split():
    arr.append(int(x))
max_so_far = arr[0]
current_sum = 0
for x in arr:
    current_sum = current_sum + x
    if current_sum > max_so_far:
        max_so_far = current_sum
    if current_sum < 0:
        current_sum = 0
print("Maximum Subarray Sum is:", max_so_far)