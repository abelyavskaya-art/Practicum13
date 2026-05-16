from itertools import combinations

numbers = input().split()

result = []

# Iterate over the size of the subset from 0 to len(numbers).
for r in range(len(numbers) + 1):
    # Generates all combinations of numbers with r elements.
    for comb in combinations(numbers, r):
        result.append(comb)

for subset in result:
    print(' '.join(subset))
