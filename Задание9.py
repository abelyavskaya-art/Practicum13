from itertools import combinations

numbers = input().split()

k = int(input())

# Generating all K-element subsets.
for comb in combinations(numbers, k):
    print(' '.join(comb))
