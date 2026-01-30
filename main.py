a = list(map(int, input().split()))
yangi = []

for x in a:
    if x not in yangi:
        yangi.append(x)

print(yangi)
