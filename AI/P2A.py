graph = {
    'A': [('B', 1), ('C', 5)],
    'B': [('D', 3), ('E', 2)],
    'C': [('F', 1)],
    'D': [("G", 4)],
    'E': [("G", 6)],
    'F': [("G", 1)],
    'G': []
}

h = {
    'A': 7,
    'B': 6,
    'C': 2,
    'D': 4,
    'E': 4,
    'F': 1,
    'G': 0
}

def best_first_search(start, goal):
    visited = set()
    queue = [start]

    while queue:
        node = min(queue, key=lambda x: h[x])
        queue.remove(node)

        if node not in visited:
            print(node, end=" ")
            visited.add(node)

            if node == goal:
                print("\nGoal Found!")
                return

            for neighbour, weight in graph[node]:
                if neighbour not in visited:
                    queue.append(neighbour)

    print("Goal Not Found!")

best_first_search('A', 'G')
