p1 = input()
p2 = input()
p3 = input()

out = ""
while True:
    if p2 and p3:
        if p2[0] == "1" and p3[0] == "1":
            out += "1"
            p2 = p2[1:]
            p3 = p3[1:]
    if p1 and p3:
        if p1[0] == "2" and p3[0] == "2":
            out += "2"
            p1 = p1[1:]
            p3 = p3[1:]
    if p1 and p2:
        if p1[0] == "3" and p2[0] == "3":
            out += "3"
            p1 = p1[1:]
            p2 = p2[1:]
    if not p1 and not p2 and not p3:
        break
print(out)