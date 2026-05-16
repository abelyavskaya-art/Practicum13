set1 = set(input().split())
set2 = set(input().split())
n = input()
if n in set1.intersection(set2):
    print("Belong")
else:
    print("Doesn't belong")
