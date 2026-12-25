from collections import deque
import heapq
import networkx as nx


# Breadth First Search

def bfs(graph, start, max_depth=3):

    queue = deque([(start, [start], 0)])

    paths = []

    while queue:

        node, path, level = queue.popleft()

        if level >= max_depth or graph.out_degree(node) == 0:

            paths.append(path)

            continue

        for neighbor in graph.neighbors(node):

            new_path = path + [neighbor]

            queue.append((neighbor, new_path, level + 1))

    return paths


# Depth First Search

def dfs(graph, start, max_depth=3):

    paths = []

    def visit(node, path, level):

        children = list(graph.neighbors(node))

        if level >= max_depth or not children:

            paths.append(path)

            return

        for child in children:

            visit(child, path + [child], level + 1)

    visit(start, [start], 0)

    return paths


# A Star Search

def a_star(graph, start, goal):

    queue = [(0, 0, start, [start])]

    visited = {}

    while queue:

        _, cost, node, path = heapq.heappop(queue)

        if node == goal:

            return path

        if node in visited and visited[node] <= cost:

            continue

        visited[node] = cost

        for neighbor in graph.neighbors(node):

            new_cost = cost + 1

            heuristic = nx.shortest_path_length(
                graph, neighbor, goal
            )

            total_cost = new_cost + heuristic

            new_path = path + [neighbor]

            heapq.heappush(
                queue,
                (total_cost, new_cost, neighbor, new_path)
            )

    return None


# Minimax Algorithm

def minimax(node, depth, maximizing):

    if depth == 2 or not node.get("children"):

        return node["value"], 1

    values = []

    visited = 1

    for child in node["children"]:

        score, count = minimax(
            child, depth + 1, not maximizing
        )

        values.append(score)

        visited += count

    if maximizing:

        return max(values), visited

    else:

        return min(values), visited


# Alpha Beta Pruning

def alpha_beta(
    node, depth, maximizing,
    alpha=float("-inf"),
    beta=float("inf")
):

    if depth == 2 or not node.get("children"):

        return node["value"], 1

    visited = 1

    if maximizing:

        value = float("-inf")

        for child in node["children"]:

            score, count = alpha_beta(
                child, depth + 1, False, alpha, beta
            )

            visited += count

            value = max(value, score)

            alpha = max(alpha, value)

            if beta <= alpha:

                break

    else:

        value = float("inf")

        for child in node["children"]:

            score, count = alpha_beta(
                child, depth + 1, True, alpha, beta
            )

            visited += count

            value = min(value, score)

            beta = min(beta, value)

            if beta <= alpha:

                break

    return value, visited