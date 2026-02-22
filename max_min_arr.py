#Find the Maximum & Minimum Element
user_input = input("Enter array elements : ")
nums = []
for x in user_input.split():
    nums.append(int(x))
if len(nums) > 0:
    max_val = nums[0]
    min_val = nums[0]
    for i in range(1, len(nums)):   
        if nums[i] > max_val:
            max_val = nums[i]   
        if nums[i] < min_val:
            min_val = nums[i]
    print("Maximum element is:", max_val)
    print("Minimum element is:", min_val)
else:
    print("Array is empty.")