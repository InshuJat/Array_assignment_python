#Find the Missing Number
user_data = input("Enter numbers from 1 to n with one missing : ")
arr = []
for x in user_data.split():
    arr.append(int(x))
n = len(arr) + 1
expected_sum = (n * (n + 1)) // 2
actual_sum = 0
for num in arr:
    actual_sum = actual_sum + num
missing_number = expected_sum - actual_sum
print("The missing number is:", missing_number)