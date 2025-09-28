def topology_sort(
    graph: dict[int, list[int]], vert: int, visited: list[bool]
) -> list[int]:

    visited[vert] = True
    order = []

    for neighbour in graph[vert]:
        if not visited[neighbour]:
            order += topology_sort(graph, neighbour, visited)

    order.append(vert)

    return order


def find_components(
    reversed_graph: dict[int, list[int]], vert: int, visited: list[bool]
) -> list[int]:
    visited[vert] = True
    component = [vert]

    for neighbour in reversed_graph[vert]:
        if not visited[neighbour]:
            component += find_components(reversed_graph, neighbour, visited)

    return component


def strongly_connected_components(graph: dict[int, list[int]]) -> list[list[int]]:

    visited = len(graph) * [False]
    reversed_graph: dict[int, list[int]] = {vert: [] for vert in range(len(graph))}

    for vert, neighbours in graph.items():
        for neighbour in neighbours:
            reversed_graph[neighbour].append(vert)

    order = []
    for i, was_visited in enumerate(visited):
        if not was_visited:
            order += topology_sort(graph, i, visited)

    components_list = []
    visited = len(graph) * [False]

    for i in range(len(graph)):
        vert = order[len(graph) - i - 1]
        if not visited[vert]:
            component__ = find_components(reversed_graph, vert, visited)
            components_list.append(component__)

    return components_list


lineCount = int(input())

# build graph
parentGraph = {}
childGraph = {}
for i in range(lineCount):
    line = input().split()
    child = line[0]
    child = child.rstrip(",")
    parent = line[-1]

    if child not in parentGraph:
        parentGraph[child] = [parent]
    else:
        parentGraph[child].append(parent)

    if parent not in childGraph:
        childGraph[parent] = [child]
    else:
        childGraph[parent].append(child)


# make a list of all the things so we can do everything using numbers
allPeople = set(childGraph.keys()).union(parentGraph.keys())
nodes:[str] = list(allPeople)
nameToIndex = {}

for i, name in enumerate(nodes):
    nameToIndex[name] = i

numberGraph = {}

for i, node in enumerate(nodes):
    numberGraph[i] = []
    if node in set(childGraph.keys()):
        for child in childGraph[node]:
            numberGraph[i].append(nameToIndex[child])

#print("-")
components = strongly_connected_components(numberGraph)
#print(components)


componentGraph = {}
otherComponentGraph = {}
for component_ in components:
    #for each component, we want to find things going into this, and things going out
    #names in this component
    names = [nodes[x] for x in component_]
    #
    # outgoings = []
    # for name in names:
    #     if name in childGraph:
    #         outgoings += childGraph[name]
    # for name in names:
    #     componentGraph[name] = outgoings

    inGoings = []
    for name in names:
        if name in parentGraph:
            inGoings += parentGraph[name]
    for name in names:
        otherComponentGraph[name] = inGoings
#print(componentGraph)
#print(otherComponentGraph)


def reverse_dfs(graph, start_node):
    explored_ = set()
    explored_.add(start_node)
    stack = []
    while stack:
        n = stack.pop()
        explored_.add(n)
        neighbors = graph[n]
        if len(neighbors) == 0:
            return n # found a top
        for neighbor in neighbors:
            if neighbor not in explored_:
                stack.append(neighbor)
    return start_node
#print("-")
grandParent = reverse_dfs(otherComponentGraph, list(otherComponentGraph.keys())[0])



def do_ending():
    # last thingy
    explored = set()
    stack = [grandParent]

    while stack:
        v = stack.pop()
        explored.add(v)
        if v in childGraph:
            for adj in childGraph[v]:
                if adj not in explored:
                    stack.append(adj)

    if explored == allPeople:
        print("possible")
    else:
        print("impossible")
do_ending()