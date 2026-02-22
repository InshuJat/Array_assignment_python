#Count Frequency of Elements
user_data = input("Enter elements of the array : ")
arr = []
for x in user_data.split():
    arr.append(int(x))
processed_elements = []
print("Element | Frequency")
for i in range(len(arr)):
    current_element = arr[i]
    is_processed = False
    for p in processed_elements:
        if p == current_element:
            is_processed = True
            break
    if is_processed == False:
        count = 0
        for j in range(len(arr)):
            if arr[j] == current_element:
                count += 1
        print(f"   {current_element}    |    {count}")
        processed_elements.append(current_element)