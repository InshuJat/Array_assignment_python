#Rearrange Array Alternately: Rearrange an array such that elements alternate between the largest and smallest.
input_str = input("Enter the array elements : ")
arr = []
for x in input_str.split():
    arr.append(int(x))
arr.sort()
n = len(arr)
result = []
left = 0          
right = n - 1   
while left <= right:
    if left != right:
        result.append(arr[right]) 
        result.append(arr[left])  
    else:
        result.append(arr[left])
    left = left + 1
    right = right - 1
print("Rearranged Array:", result)