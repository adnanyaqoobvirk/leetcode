"""
# Definition for a Node.
class Node:
    def __init__(self, val: Optional[int] = None, children: Optional[List['Node']] = None):
        self.val = val
        self.children = children if children is not None else []
"""

class Solution:
    def cloneTree(self, root: 'Node') -> 'Node':
        if not root:
            return root

        stack = [root]
        nodeMap = {}
        while stack:
            curr = stack[-1]

            if curr not in nodeMap:
                ncurr = Node(curr.val)

                for child in reversed(curr.children):
                    if child:
                        stack.append(child)
                        
                nodeMap[curr] = ncurr
            else:
                curr = stack.pop()
                ncurr = nodeMap[curr]

                for child in curr.children:
                    if child:
                        ncurr.children.append(nodeMap[child])
        
        return nodeMap[root]