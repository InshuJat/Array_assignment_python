#Find Maximum Difference (j > i)
input_str = input("Enter the array elements : ")
arr = []
for x in input_str.split():
    arr.append(int(x))
if len(arr) < 2:
    print("Need at least two elements to find a difference.")
else:
    min_element = arr[0]
    max_diff = arr[1] - arr[0]
    for i in range(1, len(arr)):
        current_diff = arr[i] - min_element
        if current_diff > max_diff:
            max_diff = current_diff
        if arr[i] < min_element:
            min_element = arr[i]
    print("Maximum Difference (j > i) is:", max_diff)