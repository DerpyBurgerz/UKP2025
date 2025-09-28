lineCount = int(input())

names = []
for i in range(lineCount):
    names.append(input().split()[1:])

selected_names = []
largest_name = ""
for name in names:
    lowest_valid_name = None
    for subname in name:
        if subname < largest_name:
            continue
        if lowest_valid_name is None or subname < lowest_valid_name:
            lowest_valid_name = subname
    if lowest_valid_name == None:
        print("impossible")
        exit()
    selected_names.append(lowest_valid_name)
    largest_name = lowest_valid_name

for n in selected_names:
    print(n)