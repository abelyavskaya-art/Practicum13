n = int(input())

faculties = {}

for stud in range(1, n + 1):
    lst = input().split()
    for word in lst:
        faculties[word] = faculties.get(word, 0) + 1

count = 0
for word in faculties:
    if faculties[word] == n:
        count += 1

print(count)
