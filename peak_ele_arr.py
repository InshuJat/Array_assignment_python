#Find Peak Element: A peak element is greater than its neighbors. Find one such element.
input_str = input("Enter the array elements : ")
arr = []
for x in input_str.split():
    arr.append(int(x))
n = len(arr)
peak = None
for i in range(n):
    left_ok = (i == 0) or (arr[i] >= arr[i - 1])
    right_ok = (i == n - 1) or (arr[i] >= arr[i + 1])
    if left_ok and right_ok:
        peak = arr[i]
        break  
print("Peak Element:", peak)