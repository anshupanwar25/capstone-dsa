from collections import deque

def bfs_shortest_path(graph, start, target):
    queue = deque([[start]])
    visited = set()

    while queue:
        path = queue.popleft()
        node = path[-1]

        if node == target:
            return path

        if node not in visited:
            visited.add(node)

            for neighbour in graph.get(node, []):
                new_path = list(path)
                new_path.append(neighbour)
                queue.append(new_path)

    return []


def dfs_depth_search(graph, start, depth, visited=None):
    if visited is None:
        visited = set()

    if depth < 0:
        return

    visited.add(start)
    print(start)

    for neighbour in graph.get(start, []):
        if neighbour not in visited:
            dfs_depth_search(graph, neighbour, depth - 1, visited)