"""
===========================================================
UNIT 8 DISCUSSION: BREADTH-FIRST SEARCH (BFS)
===========================================================

STUDENT INSTRUCTIONS:

This assignment is designed to help you understand how graphs
are traversed using Breadth-First Search (BFS) and how this
applies to real-world systems (e.g., networks, routes,
social connections).

===========================================================
"""

from collections import deque


def bfs(graph, start):
    """
    TODO (Student):
    Implement Breadth-First Search (BFS).

    Requirements:
    - Use a queue to manage traversal order.
    - Track visited nodes to prevent revisiting nodes.
    - Visit nodes level by level.
    - Return the order in which nodes were visited.

    Add comments explaining:
    - Why a queue is used.
    - Why neighbors are added to the queue.
    - How BFS differs from depth-first traversal.
    """

    # Edge case: if the start node is not in the graph (this also covers an
    # empty graph), there is nothing to traverse. Returning an empty list is
    # safer than raising a KeyError when graph[start] is looked up.
    if start not in graph:
        return []

    # A queue is used because it is FIFO (first in, first out). Nodes that
    # are discovered first get processed first, so every node at distance 1
    # is processed before any node at distance 2, and so on. That is what
    # makes the traversal "level by level". deque gives O(1) appends and
    # pops from both ends; a regular list's pop(0) would be O(n).
    queue = deque([start])

    # The visited set holds every node that has already been discovered.
    # A node is marked visited when it is ADDED to the queue (not when it is
    # removed), so the same node can never sit in the queue twice. Without
    # this, cycles in the graph (A -> B -> A) would cause an infinite loop.
    visited = {start}

    # The order in which nodes were visited, returned at the end.
    order = []

    while queue:
        # Take the node at the FRONT of the queue (the oldest discovered).
        current = queue.popleft()
        order.append(current)

        # Neighbors are added to the BACK of the queue so they are processed
        # only after everything already waiting in line. This guarantees the
        # current level finishes before the next level starts.
        # graph.get() is used so a neighbor that has no entry of its own in
        # the adjacency list does not crash the traversal.
        for neighbor in graph.get(current, []):
            if neighbor not in visited:
                visited.add(neighbor)
                queue.append(neighbor)

    # How BFS differs from DFS: DFS uses a stack (or recursion), which is
    # LIFO, so it follows one path as deep as possible before backtracking.
    # BFS uses a queue, so it spreads out evenly from the start node. As a
    # result, BFS finds the shortest path (fewest edges) in an unweighted
    # graph, and DFS does not.
    return order


def bfs_levels(graph, start):
    """
    Helper added for this assignment: returns the BFS level (distance in
    edges from the start node) of every reachable node. It uses the same
    queue logic as bfs(), but it stores a distance instead of only an order.
    It is used in main() to show that BFS really visits level by level.
    """
    if start not in graph:
        return {}

    levels = {start: 0}
    queue = deque([start])
    while queue:
        current = queue.popleft()
        for neighbor in graph.get(current, []):
            if neighbor not in levels:
                # A neighbor is always exactly one level further than the
                # node it was discovered from.
                levels[neighbor] = levels[current] + 1
                queue.append(neighbor)
    return levels


def add_edge(graph, u, v):
    """
    Helper added for this assignment: adds an undirected edge u - v to the
    adjacency list. Nodes that do not exist yet are created automatically,
    and duplicate edges are ignored.
    """
    graph.setdefault(u, [])
    graph.setdefault(v, [])
    if v not in graph[u]:
        graph[u].append(v)
    if u not in graph[v]:
        graph[v].append(u)


def display_graph(graph):
    """Helper added for this assignment: prints the adjacency list, one node per line."""
    if not graph:
        print("  (empty graph)")
        return
    for node, neighbors in graph.items():
        print(f"  {node:<14} -> {', '.join(neighbors) if neighbors else '(no neighbors)'}")


def display_levels(graph, start):
    """Helper added for this assignment: prints the nodes grouped by BFS level."""
    levels = bfs_levels(graph, start)
    by_level = {}
    for node, level in levels.items():
        by_level.setdefault(level, []).append(node)
    for level in sorted(by_level):
        print(f"  Level {level}: {', '.join(by_level[level])}")


def main():
    print("=== UNIT 8: BREADTH-FIRST SEARCH ===")

    # ===============================
    # TODO (Student): CREATE A GRAPH
    # ===============================
    #
    # Requirements:
    # 1. Create a graph using an adjacency list.
    # 2. Include at least 6 nodes.
    # 3. Include multiple connections between nodes.
    # 4. Clearly display the graph structure.
    # 5. Use comments to explain what the nodes and edges represent.

    # Real-world example: a small social network, like the one a site uses
    # for "People You May Know" friend suggestions.
    # - Each node is a person.
    # - Each edge is a friendship between two people.
    # Friendships go both ways, so the graph is undirected and every edge
    # appears in both people's lists.
    # The dictionary is an adjacency list: each key is a person and its
    # value is the list of that person's friends.
    graph = {
        "Mateusz": ["Anna", "Ben"],
        "Anna":    ["Mateusz", "Chloe", "Emma"],
        "Ben":     ["Mateusz", "Chloe", "David"],
        "Chloe":   ["Anna", "Ben", "Emma"],
        "David":   ["Ben"],
        "Emma":    ["Anna", "Chloe"],
    }

    print("\n=== GRAPH STRUCTURE ===")
    print("Social network graph (adjacency list):")
    display_graph(graph)

    # ===============================
    # TODO (Student): BFS TRAVERSAL
    # ===============================
    #
    # Requirements:
    # 1. Select a starting node.
    # 2. Perform BFS traversal.
    # 3. Display the traversal order.
    # 4. Use comments to explain how BFS visits nodes level by level.
    # 5. Add at least one additional node or edge
    #    and demonstrate the updated traversal.

    print("\n=== BFS TRAVERSAL ===")

    # Start from the person we want friend suggestions for.
    start = "Mateusz"
    print(f"BFS starting from {start}:")
    print("  Order:", " -> ".join(bfs(graph, start)))

    # Level by level:
    # Level 0 is the start node (Mateusz).
    # Level 1 is his direct friends (Anna, Ben), all visited before
    #   anyone further away.
    # Level 2 is friends of his friends that he is not friends with yet
    #   (Chloe, Emma, David). These are the best "People You May Know"
    #   suggestions, because they share a mutual friend with him.
    print("  Levels:")
    display_levels(graph, start)

    # Add a new person, Frank, who becomes friends with David and Chloe.
    # The traversal now reaches one more node.
    print("\nAdding node 'Frank' with edges to David and Chloe...")
    add_edge(graph, "David", "Frank")
    add_edge(graph, "Chloe", "Frank")
    display_graph(graph)
    print(f"Updated BFS starting from {start}:")
    print("  Order:", " -> ".join(bfs(graph, start)))
    print("  Levels:")
    display_levels(graph, start)
    # Frank is at level 3 because the shortest path to him is
    # Mateusz -> Ben -> Chloe (or David) -> Frank. He is visited only
    # once even though two different friends lead to him, because the visited
    # set blocks the second discovery.

    # ===============================
    # TODO (Student): EDGE CASES
    # ===============================
    #
    # Demonstrate at least two edge cases.
    #
    # Example ideas:
    # - Start from a different node
    # - Use a disconnected graph
    # - Handle a missing start node safely
    # - Graph containing only one node
    # - Empty graph
    #
    # Explain what happens in each case.

    print("\n=== EDGE CASE TESTS ===")

    # Edge case 1: start from a different node. The same graph produces a
    # different order because BFS works outward from wherever it starts.
    # Starting from David, Ben and Frank are level 1, and Mateusz
    # (the first start node) is now two levels away.
    print("1) Different start node (David):")
    print("  Order:", " -> ".join(bfs(graph, "David")))

    # Edge case 2: disconnected graph. Grace and Henry are friends with
    # each other but with nobody else in the network. BFS from Mateusz
    # never reaches them, because BFS only visits nodes that have a path
    # from the start node.
    disconnected = {node: list(neighbors) for node, neighbors in graph.items()}
    add_edge(disconnected, "Grace", "Henry")
    print("2) Disconnected graph (Grace and Henry are a separate component):")
    result = bfs(disconnected, "Mateusz")
    print("  Order:", " -> ".join(result))
    print("  Grace reached?", "Grace" in result)

    # Edge case 3: missing start node. Looking up graph["Zoe"] directly
    # would raise a KeyError. bfs() checks for the node first and returns
    # an empty list instead.
    print("3) Missing start node ('Zoe'):")
    print("  Result:", bfs(graph, "Zoe"))

    # Edge case 4: graph with only one node and no edges. The traversal
    # contains just the start node.
    print("4) Single-node graph:")
    print("  Result:", bfs({"Solo": []}, "Solo"))

    # Edge case 5: empty graph. No node can be the start, so the result
    # is an empty list (handled by the same check as edge case 3).
    print("5) Empty graph:")
    print("  Result:", bfs({}, "Mateusz"))


if __name__ == "__main__":
    main()
