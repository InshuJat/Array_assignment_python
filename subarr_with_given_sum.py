#Find Subarray with Given Sum.
input_str = input("Enter the array elements: ")
arr = []
for x in input_str.split():
    arr.append(int(x))
target = int(input("Enter the target sum: "))
current_sum = 0
start = 0
found = False
for end in range(len(arr)):
    current_sum = current_sum + arr[end]
    while current_sum > target and start < end:
        current_sum = current_sum - arr[start]
        start = start + 1
    if current_sum == target:
        result = []
        for i in range(start, end + 1):
            result.append(arr[i])
        print("Subarray found:", result)
        found = True
        break
if not found:
    print("No subarray found with the given sum.")