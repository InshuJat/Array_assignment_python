#Check if Array is Sorted
user_data = input("Enter elements of the array : ")
arr = []
for x in user_data.split():
    arr.append(int(x))
violations = 0
for i in range(len(arr) - 1):
    if arr[i] > arr[i + 1]:
        violations = violations + 1
if violations == 0:
    print("The array is sorted.")
else:
    print("The array is NOT sorted.")