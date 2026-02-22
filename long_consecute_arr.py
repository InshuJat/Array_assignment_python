#Find the Longest Consecutive Sequence: Find the length of the longest consecutive sequence of integers.
input_str = input("Enter the array elements : ")
arr = []
for x in input_str.split():
    arr.append(int(x))
nums_set = set(arr)
longest_streak = 0
for x in nums_set:
    if (x - 1) not in nums_set:
        current_num = x
        current_streak = 1
        while (current_num + 1) in nums_set:
            current_num += 1
            current_streak += 1
        if current_streak > longest_streak:
            longest_streak = current_streak
print("Length of the longest consecutive sequence:", longest_streak)