from collections import deque

test1=[[3, 2, 1], [[1, 2], [1, 0]], [2], 1]
test2=[[4, 4, 1], [[1, 3], [2, 3], [0, 1], [0, 2]], [3], 0]
test3=[[12, 23, 1], [[11, 6], [0, 9], [1, 2], [0, 1], [10, 1], [11, 5], [2, 3], [4, 5], [8, 9], [6, 7], [7, 8], [0, 6], [3, 4], [0, 2], [11, 7], [0, 8], [0, 4], [9, 10], [0, 5], [0, 7], [0, 3], [0, 10], [5, 6]], [0], 11]
test4=[[38, 79, 3], [[28, 36], [0, 2], [3, 34], [29, 21], [37, 35], [28, 32], [0, 10], [37, 2], [4, 5], [13, 14], [34, 35], [27, 19], [28, 34], [30, 31], [18, 26], [0, 9], [7, 8], [18, 24], [18, 23], [0, 5], [16, 17], [29, 30], [10, 11], [0, 12], [15, 16], [0, 11], [0, 17], [18, 22], [23, 24], [0, 7], [35, 23], [22, 23], [1, 2], [0, 13], [18, 27], [25, 26], [32, 33], [28, 31], [24, 25], [28, 35], [21, 22], [4, 33], [28, 29], [36, 22], [18, 25], [37, 23], [18, 21], [5, 6], [19, 20], [0, 14], [35, 36], [9, 10], [0, 6], [20, 21], [0, 3], [33, 34], [14, 15], [28, 33], [11, 12], [12, 13], [17, 1], [18, 19], [36, 29], [0, 4], [0, 15], [0, 1], [18, 20], [2, 3], [0, 16], [8, 9], [0, 8], [26, 27], [28, 30], [3, 4], [31, 32], [6, 7], [37, 1], [37, 24], [35, 2]], [0, 18, 28], 37]
test5=[[8, 13, 2], [[6, 2], [7, 3], [6, 3], [5, 3], [3, 4], [7, 1], [2, 0], [0, 1], [0, 3], [1, 3], [2, 3], [7, 4], [6, 5]], [4, 5], 0]
test6=[[10, 14, 4], [[2, 6], [9, 7], [0, 7], [9, 8], [8, 2], [7, 1], [9, 2], [3, 1], [2, 5], [0, 8], [4, 1], [9, 1], [0, 9], [2, 1]], [3, 4, 5, 6], 0]
test7=[[12, 20, 2], [[0, 9], [6, 1], [0, 6], [0, 3], [0, 2], [11, 5], [10, 11], [11, 9], [10, 9], [8, 9], [5, 9], [4, 5], [0, 4], [0, 1], [3, 4], [8, 10], [0, 5], [1, 2], [6, 7], [2, 3]], [0, 7], 8]
test8=[[22, 37, 7], [[5, 1], [1, 2], [2, 3], [3, 4], [4, 5], [0, 1], [0, 2], [0, 3], [0, 4], [0, 5], [5, 7], [1, 8], [2, 9], [3, 10], [10, 6], [7, 8], [8, 9], [3, 9], [2, 8], [4, 10], [7, 12], [4, 14], [14, 6], [13, 5], [13, 6], [1, 15], [6, 16], [7, 17], [17, 6], [10, 18], [9, 19], [6, 11], [12, 1], [7, 20], [21, 9], [21, 10], [21, 3]], [11, 12, 15, 16, 18, 19, 20], 0]
test9=[[37, 81, 4], [[2, 5], [14, 13], [16, 13], [19, 21], [13, 7], [16, 8], [35, 5], [2, 35], [10, 0], [8, 3], [23, 16], [0, 1], [31, 17], [19, 22], [12, 11], [1, 2], [1, 4], [14, 9], [17, 16], [30, 29], [32, 22], [28, 26], [24, 23], [20, 19], [15, 13], [18, 17], [6, 1], [29, 28], [15, 14], [9, 13], [32, 18], [25, 26], [1, 7], [34, 35], [33, 34], [27, 16], [27, 26], [23, 25], [33, 3], [16, 30], [25, 24], [3, 2], [5, 4], [31, 32], [27, 25], [19, 3], [17, 8], [4, 2], [32, 17], [10, 11], [29, 27], [30, 27], [6, 4], [24, 15], [9, 10], [34, 2], [9, 7], [11, 6], [33, 2], [14, 10], [12, 6], [0, 6], [19, 17], [20, 3], [21, 20], [21, 32], [15, 16], [0, 9], [23, 27], [11, 0], [28, 27], [22, 18], [3, 1], [23, 15], [18, 19], [7, 0], [19, 8], [21, 22], [7, 36], [13, 36], [8, 36]], [0, 16, 18, 26], 2]
test10=[[49, 62, 17], [[1, 0], [1, 2], [2, 3], [3, 4], [4, 5], [3, 6], [7, 3], [9, 5], [5, 8], [13, 0], [14, 13], [15, 14], [16, 13], [17, 14], [18, 15], [19, 15], [19, 20], [19, 18], [18, 20], [22, 20], [0, 23], [23, 14], [23, 16], [21, 20], [24, 21], [24, 17], [28, 27], [27, 29], [27, 26], [26, 25], [25, 21], [21, 30], [30, 34], [31, 35], [32, 36], [38, 33], [33, 37], [33, 32], [32, 31], [31, 30], [33, 39], [9, 40], [39, 40], [41, 2], [39, 42], [42, 43], [43, 10], [34, 46], [35, 45], [37, 40], [41, 46], [44, 45], [44, 40], [7, 41], [5, 10], [47, 12], [11, 47], [10, 47], [43, 47], [46, 48], [45, 48], [48, 7]], [6, 7, 8, 9, 11, 12, 16, 17, 18, 22, 28, 29, 34, 35, 36, 37, 38], 0]
tests=[test1,test2,test3,test4,test5,test6,test7,test8,test9,test10]

def generate_graph() -> list:
    graph = [[0 for x in range(n)] for y in range(n)]
    for i in range(n):
        for j in range(n):
            if i != j:
                for link in links:
                    if i in link and j in link:
                        graph[i][j] = 1
    return graph


def findShortestRoutes(start):
    queue = deque([[start]])
    shortest_paths = []
    shortest_length = None
    visited_depth = {start: 0}

    while queue:
        path = queue.popleft()
        node = path[-1]
        depth = len(path)

        if shortest_length is not None and depth > shortest_length:
            break

        if node in exits:
            shortest_length = depth
            shortest_paths.append(path)
            continue

        for i, link in enumerate(grid[node]):
            if link == 1:
                if i not in visited_depth or visited_depth[i] >= depth:
                    visited_depth[i] = depth
                    queue.append(path + [i])

    return shortest_paths


def node_with_most_exits():
    visited = set()
    best_nodes = []
    max_exits = -1

    for node in range(n):
        if node not in visited:
            queue = deque([node])
            component = []
            exit_count = 0
            visited.add(node)

            while queue:
                u = queue.popleft()
                component.append(u)

                if u in exits:
                    exit_count += 1

                for i, link in enumerate(grid[u]):
                    if link == 1 and i not in visited:
                        visited.add(i)
                        queue.append(i)

            if exit_count > max_exits:
                max_exits = exit_count
                best_nodes = component.copy()
            elif exit_count == max_exits:
                best_nodes.extend(component)

    return best_nodes, max_exits

test = tests[9]
n=test[0][0]
l=test[0][1]
e=test[0][2]
links = test[1]
exits = test[2]
grid = generate_graph()
for row in grid:
    print(row)
print(node_with_most_exits())
routes={}
for route in findShortestRoutes(test[3])[-2:]:
    if route[-2] in routes:
        routes[route[-2]]+=1
    else:
        routes[route[-2]]=1
max_key = max(routes, key=routes.get)
for route in findShortestRoutes(test[3])[-2:]:
    if max_key in route:
        print(route[-2:])
        break
# print(findShortestRoutes(test[3])[-2:])