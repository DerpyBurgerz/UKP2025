class Ingredient:
    name: str
    min_val: float
    max_val: float
    naive_min: float
    naive_max: float

    def __init__(self):
        self.min_val = -1
        self.max_val = -1
        self.naive_min =0
        self.naive_max = 0
        self.naive_total_below = 0

    def __str__(self):
        print(f"{self.min_val}, {self.max_val}, {self.naive_min}")

lines = int(input())

ingredients = []

predet = 0
for i in range(lines):
    line = input().split()
    ingredient = Ingredient()
    if len(line) == 1:
        pass
    else:
        value = float(line[1])
        ingredient.min_val = value
        ingredient.max_val = value
        predet += value
    ingredient.name = line[0]
    ingredients.append(ingredient)



current_naive_min = 0
for (i, ingredient) in enumerate(reversed(ingredients)):
    if ingredient.min_val != -1:
        current_naive_min = ingredient.min_val
    ingredient.naive_min = current_naive_min

current_naive_max = 100
for (i, ingredient) in enumerate(ingredients):
    if ingredient.max_val != -1:
        current_naive_max = ingredient.max_val
    ingredient.naive_max = current_naive_max


total_naive_below = 0
for (i, ingredient) in enumerate(ingredients):
    ingredient.naive_total_below = total_naive_below
    total_naive_below += ingredient.naive_total_below

groupCounter = 0
for (i, ingredient) in enumerate(ingredients):
    if ingredient.min_val != -1:
        groupCounter = 0
        continue

    if groupCounter == 0: # is top of group
        ingredient.max = min(ingredient.naive_max, 100-predet-ingredient.naive_total_below) #w orng
        groupCounter += 1
        continue
    else:
        ingredient.max = min(ingredient.naive_max, (100-predet-ingredient.naive_total_below)/(groupCounter + 1)) #w orng
        groupCounter += 1

