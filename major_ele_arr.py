#Find Majority Element: Find the element that appears more than n/2 times
input_str = input("Enter the array elements : ")
arr = []
for x in input_str.split():
    arr.append(int(x))
n = len(arr)
majority_threshold = n // 2
majority_element = "None"
unique_elements = set(arr)
for candidate in unique_elements:
    count = 0
    for num in arr:
        if num == candidate:
            count += 1
    if count > majority_threshold:
        majority_element = candidate
        break
print("Majority Element:", majority_element)