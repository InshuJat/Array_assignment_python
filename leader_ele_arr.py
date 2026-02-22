#Find the Leaders in an Array
user_data = input("Enter elements of the array : ")
arr = []
for x in user_data.split():
    arr.append(int(x))
leaders = []
for i in range(len(arr)):
    current_element = arr[i]
    is_leader = True
    for j in range(i + 1, len(arr)):
        if arr[j] >= current_element:
            is_leader = False
            break
    if is_leader:
        leaders.append(current_element)
print("The leader elements are:", leaders)