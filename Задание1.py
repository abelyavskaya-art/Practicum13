lst = list(map(int, input().split()))
number = int(input())

counter = {}
for num in lst:
    counter[num] = counter.get(num, 0) + 1

repeat = {num for num, count in counter.items() if count > 1}

print(number in repeat)
