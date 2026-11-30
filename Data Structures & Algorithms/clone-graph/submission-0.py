"""
# Definition for a Node.
class Node:
    def __init__(self, val = 0, neighbors = None):
        self.val = val
        self.neighbors = neighbors if neighbors is not None else []
"""

class Solution:
    def cloneGraph(self, node: Optional['Node']) -> Optional['Node']:
        if node is None:
            return None

        base = Node(node.val)
        seen = {node: base}
        queue = []
        for neigh in node.neighbors:
            queue.append([base, neigh])

        while len(queue) != 0:
            ndArr = queue.pop(0)
            frm = ndArr[0]
            neigh = ndArr[1]

            # Circular. Just connect rather than make
            if neigh in seen: 
                frm.neighbors.append(seen[neigh])
                continue

            # Make a new neighbor
            newNeigh = Node(neigh.val)
            frm.neighbors.append(newNeigh)
            for nb in neigh.neighbors:
                queue.append([newNeigh, nb])

            seen[neigh] = newNeigh

        return base 

