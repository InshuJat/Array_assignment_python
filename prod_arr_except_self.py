#Product of Array Except Self
#Given an array, return a new array where each element is the product of all elements except itself.
#Do not use division.
#Input: [1,2,3,4]
#Output: [24,12,8,6]


input_str = input("Enter the array elements : ")
nums = []
for x in input_str.split():
    nums.append(int(x))
n = len(nums)
result = [1] * n
left_product = 1
for i in range(n):
    result[i] = left_product
    left_product = left_product * nums[i]
right_product = 1
for i in range(n - 1, -1, -1):
    result[i] = result[i] * right_product
    right_product = right_product * nums[i]
print("Product of array except self:", result)