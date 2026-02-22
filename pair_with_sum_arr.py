#Find Pair with Given Sum
user_data = input("Enter elements of the array : ")
arr = []
for x in user_data.split():
    arr.append(int(x))
target = int(input("Enter the target sum : "))
found = False
for i in range(len(arr)):
    for j in range(i + 1, len(arr)):
        if arr[i] + arr[j] == target:
            print(f"Pair found: {arr[i]} and {arr[j]}")
            found = True
            break 
    if found:
        break 
if not found:
    print("No pair with the given sum exists in the array.")