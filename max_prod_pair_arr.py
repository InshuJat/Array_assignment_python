#Find Maximum Product Pair: Find two elements whose product is maximum.
input_str = input("Enter the array elements : ")
arr = []
for x in input_str.split():
    arr.append(int(x))
n = len(arr)
if n < 2:
    print("Array must have at least two elements.")
else:
    arr.sort()
    prod1 = arr[n-1] * arr[n-2]
    prod2 = arr[0] * arr[1]
    if prod1 > prod2:
        print("Max Product Pair:", arr[n-2], "and", arr[n-1])
        print("Maximum Product:", prod1)
    else:
        print("Max Product Pair:", arr[0], "and", arr[1])
        print("Maximum Product:", prod2)