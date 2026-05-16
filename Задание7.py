from itertools import permutations

# Read string and convert to list.
numbers = input().split()

# Generating all permutations in lexicographic order.
for perm in permutations(sorted(numbers)):
    print(' '.join(perm))
