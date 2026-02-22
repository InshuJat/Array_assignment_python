#Find All Subarrays
input_str = input("Enter the array elements : ")
arr = []
for x in input_str.split():
    arr.append(int(x))
n = len(arr)
print("All possible subarrays are:")
for start in range(n):
    for end in range(start, n):
        current_subarray = []
        for i in range(start, end + 1):
            current_subarray.append(arr[i])
        print(current_subarray)
        