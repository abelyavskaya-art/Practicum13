n = int(input())

result = set(range(2, n))

for num in range(2, int(n ** 0.5) + 1):
    if num in result:
        for j in range(num * num, n, num):
            # Delete element if it exists in the set.
            result.discard(j)

print(result)
