w = input()
d = {}
for c in w:
    if c not in d:
        d[c] = 1
    else:
        d[c] += 1


foundUneven = False
for value in d.values():
    if value % 2 == 1:
        if foundUneven == True:
            print("no")
            exit()
        foundUneven = True

print("yes")