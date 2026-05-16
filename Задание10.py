nums = list(map(int, input().split()))

nums.sort()
n = len(nums)
result = []

for i in range(n - 2):
    # Skip duplicates for the first element.
    if i > 0 and nums[i] == nums[i - 1]:
        continue

    # Pointers.
    left = i + 1
    right = n - 1

    while left < right:
        current_sum = nums[i] + nums[left] + nums[right]

        if current_sum < 0:
            left += 1
        elif current_sum > 0:
            right -= 1
        else:
            result.append([nums[i], nums[left], nums[right]])

            # Skipping duplicates for left
            while left < right and nums[left] == nums[left + 1]:
                left += 1
            # Skipping duplicates for right
            while left < right and nums[right] == nums[right - 1]:
                right -= 1

            left += 1
            right -= 1

print(result)
