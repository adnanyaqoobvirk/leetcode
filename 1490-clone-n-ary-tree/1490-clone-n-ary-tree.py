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
            return None
        
        nroot = Node(root.val)
        for child in root.children:
            if child:
                nroot.children.append(self.cloneTree(child))
        
        return nroot