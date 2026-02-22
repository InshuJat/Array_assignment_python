#Find the Sum of Elements
user_input = input("Enter elements of the array : ")
arr = []
for x in user_input.split():
    arr.append(int(x))
total_sum = 0
for i in range(len(arr)):
    total_sum = total_sum + arr[i]
print("The sum of all elements in the array is:", total_sum)