#Find the Second Largest Element
user_data = input("Enter elements of the array : ")
arr = []
for x in user_data.split():
    arr.append(int(x))
if len(arr) < 2:
    print("Array must have at least two elements to find the second largest.")
else:
    largest = -float('inf')
    second_largest = -float('inf')
    for i in range(len(arr)):
        if arr[i] > largest:
            second_largest = largest
            largest = arr[i]
        elif arr[i] > second_largest and arr[i] != largest:
            second_largest = arr[i]
    if second_largest == -float('inf'):
        print("There is no second largest element.")
    else:
        print("The second largest element is:", second_largest)


     