#Find Duplicates in an Array
user_data = input("Enter elements of the array : ")
arr = []
for x in user_data.split():
    arr.append(int(x))
duplicates = []
seen_elements = []
for i in range(len(arr)):
    current = arr[i]
    is_already_seen = False
    for x in seen_elements:
        if x == current:
            is_already_seen = True
            break
    if is_already_seen:
        already_in_duplicates = False
        for d in duplicates:
            if d == current:
                already_in_duplicates = True
                break    
        if not already_in_duplicates:
            duplicates.append(current)
    else:
        seen_elements.append(current)
if len(duplicates) > 0:
    print("Duplicate elements are:", duplicates)
else:
    print("No duplicates found in the array.")