nums = [3, 8, 5, 10, 7, 4]
count = 0

for n in nums:
    if n % 2 == 0:
        count += 1
b = sum(nums)
print("Even count:", count)
print("Sum:", b)