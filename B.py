d = int(input())

ao = input().split()
a = int(ao[0])
o = int(ao[1])

dado = input().split()
da = int(dado[0])
do = int(dado[1])

a_new = max(0, a - d * da)
o_new = max(0, o - d * do)

print(a_new / (a_new + o_new) * 100)