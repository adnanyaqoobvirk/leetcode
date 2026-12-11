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

        def helper(curr: 'Node') -> int:
            if not curr:
                return 0

            max_height, second_max_height = 0, 0
            for child in curr.children:
                child_height = helper(child)
                if child_height > max_height:
                    second_max_height = max_height
                    max_height = child_height
                elif child_height > second_max_height:
                    second_max_height = child_height

            nonlocal max_diameter
            max_diameter = max(max_diameter, max_height + second_max_height)

            return max_height + 1
        
        max_diameter = 0
        helper(root)
        return max_diameter