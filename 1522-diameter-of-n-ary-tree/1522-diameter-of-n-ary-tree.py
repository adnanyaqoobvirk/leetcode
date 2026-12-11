"""
# Definition for a Node.
class Node:
    def __init__(self, val: Optional[int] = None, children: Optional[List['Node']] = None):
        self.val = val
        self.children = children if children is not None else []
"""

class Solution:
    def diameter(self, root: 'Node') -> int:
        """
        :type root: 'Node'
        :rtype: int
        """

        def helper(curr: 'Node', depth: int) -> int:
            if not curr:
                return depth
            
            max_depth = second_max_depth = depth
            for child in curr.children:
                max_leaf_depth = helper(child, depth + 1)
                if max_leaf_depth > max_depth:
                    second_max_depth = max_depth
                    max_depth = max_leaf_depth
                elif max_leaf_depth > second_max_depth:
                    second_max_depth = max_leaf_depth
            
            nonlocal diameter
            diameter = max(diameter, max_depth + second_max_depth - 2 * depth)

            return max_depth

        diameter = 0
        helper(root, 0)
        return diameter