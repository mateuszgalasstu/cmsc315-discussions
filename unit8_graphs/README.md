# Unit 8 Discussion: Breadth-First Search (BFS)

## Overview

This assignment explores graph traversal using Breadth-First Search (BFS).

For this assignment, I implemented BFS in Python and used it on a small social network, like the one a site uses for "People You May Know" suggestions. The nodes were people, and the edges were friendships between them. The program displayed the graph, ran BFS from one person, showed the people grouped by level, added a new person to the network, and tested several edge cases.

## Learning Objectives

- Represent graphs using adjacency lists
- Implement BFS
- Use queues in graph traversal
- Analyze graph traversal behavior

### Represent graphs using adjacency lists
I stored the graph in a Python dictionary. Each key was a node, and each value was a list of the nodes it was directly connected to. Since friendships go both ways, the graph was undirected, so every edge was listed in both nodes' lists. I also wrote an `add_edge()` function that added an edge in both directions, created any node that did not exist yet, and ignored duplicate edges.

### Implement BFS
I wrote `bfs()` so that it returned the order in which nodes were visited. It first checked whether the start node was in the graph and returned an empty list if it was not. Then it used a queue to process nodes and a set to keep track of visited nodes, so no node was visited twice and cycles in the graph could not cause an infinite loop.

### Use queues in graph traversal
I used `deque` from the `collections` module as the queue, because removing from the front with `popleft()` takes O(1) time, while `pop(0)` on a regular list takes O(n). I explained in the comments that the queue is first in, first out, so nodes found first were processed first. New neighbors were added to the back of the queue, so the whole current level was finished before the next level started. I also marked each node as visited when it was added to the queue instead of when it was removed, so the same node could not be added twice.

### Analyze graph traversal behavior
I wrote a `bfs_levels()` function that recorded how many edges each node was from the start node, and the program printed the nodes grouped by level. This showed that BFS visited every level 1 node before any level 2 node. I documented in the comments that BFS runs in O(V + E) time and finds the shortest path in an unweighted graph, while DFS uses a stack and goes as deep as possible down one path before backtracking.

## Requirements

1. Create a graph.
2. Perform BFS traversal.
3. Add nodes or edges.
4. Demonstrate edge cases.
5. Analyze BFS behavior.
6. Create a real-world graph example.

### 1. Create a graph
I created a graph with 6 people: Mateusz, Anna, Ben, Chloe, David, and Emma. It had 7 friendships, and most people had more than one friend. The program printed the adjacency list so the structure was easy to see.

### 2. BFS traversal
I ran BFS starting from Mateusz. The traversal order was `Mateusz -> Anna -> Ben -> Chloe -> Emma -> David`. Level 0 was Mateusz, level 1 was his direct friends Anna and Ben, and level 2 was Chloe, Emma, and David, who were friends of his friends.

### 3. Add nodes or edges
I added a new person, Frank, who became friends with David and Chloe. The updated traversal was `Mateusz -> Anna -> Ben -> Chloe -> Emma -> David -> Frank`. Frank was at level 3, and he was only visited once even though two different friends led to him.

### 4. Edge cases
- **Different start node:** Starting from David gave a different order, `David -> Ben -> Frank -> Mateusz -> Chloe -> Anna -> Emma`, because BFS spreads out from wherever it starts.
- **Disconnected graph:** I added Grace and Henry, who were friends only with each other. BFS from Mateusz never reached them, which showed that BFS only visits nodes that have a path from the start node.
- **Missing start node:** `bfs(graph, "Zoe")` returned `[]` instead of raising a KeyError.
- **Single-node graph:** BFS returned only the start node.
- **Empty graph:** BFS returned an empty list.

### 5. Analyze BFS behavior
BFS visited nodes in order of how close they were to the start node, which made it find the shortest path in an unweighted graph. Each node was added to the queue once and each edge was checked once, so the running time was O(V + E). The trade-off was memory, because on a wide graph the queue could hold a whole level of nodes at once.

### 6. Real-world graph example
I used a social network's friend suggestions as my example. BFS fits this well because it finds a person's closest connections first. The level 2 nodes were friends of friends, who share at least one mutual friend with the person, so they were the best people to suggest. Social media sites use the same idea for "People You May Know."

## Discussion Board Reflection

After completing the programming assignment, add this reflection to your initial discussion post in LEO.

Your reflection should be approximately 150–200 words and address the following questions:

1. What concepts or skills did you learn while completing this assignment?
2. What challenges did you encounter, and how did you overcome them?
3. Compare BFS and DFS conceptually and describe real-world applications and use cases.

### My Reflection

This assignment helped me understand how graphs are stored with adjacency lists and how BFS uses a queue to explore a graph one level at a time. I also learned why `deque` is a better choice for a queue in Python than a regular list.

One challenge I had was deciding when to mark a node as visited. If a node is only marked when it is taken out of the queue, two neighbors can both add the same node before it is processed. Marking nodes when they were added to the queue fixed this. I also had to make sure a missing start node did not crash the program, so I checked for it before starting.

BFS uses a queue and visits all nodes at one distance before moving further out, so it finds the shortest path in an unweighted graph. DFS uses a stack or recursion and goes as deep as possible down one path before backtracking. BFS is useful for things like friend suggestions on social media, GPS routing on simple maps, and finding the fewest connections between two people. DFS is better for solving mazes, finding cycles, and ordering tasks that depend on each other.