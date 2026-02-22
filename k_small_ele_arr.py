#Find the Kth Smallest Element
input_str = input("Enter the array elements : ")
arr = []
for x in input_str.split():
    arr.append(int(x))
k = int(input("Enter the value of K: "))
n = len(arr)
arr.sort()
if k > 0 and k <= n:
    kth_element = arr[k - 1]
    print("The", k, "smallest element is:", kth_element)
else:
    print("Invalid value of K. Please enter a value between 1 and", n)