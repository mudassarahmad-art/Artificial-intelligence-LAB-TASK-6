# Q1
graph = {
    'A': ['B', 'C'],
    'B': ['D', 'E'],
    'C': ['F'],
    'D': ['G', 'H'],
    'E': [],
    'F': ['I', 'K'],
    'G': [],
    'H': ['L'],
    'I': [],
    'K': ['M'],
    'L': [],
    'M': []
}
def bfs(nodes, visit=[]):
    if not nodes:
        return
    next = []
    for node in nodes:
        if node not in visit:
            print(node, end=" ")
            visit.append(node)
            next.extend(graph[node])
    bfs(next, visit)
print("bfs without Queue and without Node:")
bfs(['A'])
#Q2
# Q2: BFS with Queue & Node

from collections import deque
class Node:
    def __init__(self, value):
        self.value = value
        self.children = []
def bfs(root):
    visited = set()
    queue = deque([root])
    while queue:
        node = queue.popleft()
        if node.value not in visited:
            print(node.value, end=" ")
            visited.add(node.value)
            for child in node.children:
                queue.append(child)
A = Node('A')
B = Node('B')
C = Node('C')
D = Node('D')
E = Node('E')
F = Node('F')
A.children = [B, C]
B.children = [D, E]
C.children = [F]
print("\nBFS with Queue & Node:")
bfs(A)