#Find the First Missing Positive: Find the smallest positive integer missing in the array.
input_str = input("Enter the array elements : ")
arr = []
for x in input_str.split():
    arr.append(int(x))
nums_set = set(arr)
missing = 1
while missing in nums_set:
    missing = missing + 1
print("The first missing positive integer is:", missing)