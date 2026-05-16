sladkoegkin = set(input().split())
n = int(input())
friends = set()

for pers in range(n):
    friends.update(input().split())

print(len(sladkoegkin - friends))
