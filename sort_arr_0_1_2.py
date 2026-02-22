#Sort an Array of 0s, 1s, and 2s: Sort an array consisting of only 0s, 1s, and 2s.
input_str = input("Enter the elements only 0, 1, 2 : ")
arr = []
for x in input_str.split():
    arr.append(int(x))
count0 = 0
count1 = 0
count2 = 0
for num in arr:
    if num == 0:
        count0 += 1
    elif num == 1:
        count1 += 1
    elif num == 2:
        count2 += 1
sorted_arr = []
for i in range(count0):
    sorted_arr.append(0)
for i in range(count1):
    sorted_arr.append(1)
for i in range(count2):
    sorted_arr.append(2)
print("Sorted Array:", sorted_arr)