class InSpec:
    def __init__(self, name, index, percentage):
        self.name = name
        self.index = index
        self.percentage = percentage

class InNotSpec:
    def __init__(self, name, index):
        self.name = name
        self.index = index
        self.minimum = None
        self.maximum = None


ingredients = int(input())

specified = []
not_specified = []
for i in range(ingredients):
    args = input().split()
    if len(args) == 1:
        not_specified.append(InNotSpec(args[0], i))
    else:
        specified.append(InSpec(args[0], i, float(args[1])))

nonspec_groups = []

for i in range(ingredients)