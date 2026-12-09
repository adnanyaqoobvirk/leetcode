# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def largestBSTSubtree(self, root: TreeNode | None) -> int:
        def helper(curr: TreeNode | Non) -> Tuple[int, int, float]:
            if not curr:
                return [inf, -inf, 0]

            left_min, left_max, left_size = helper(curr.left)
            right_min, right_max, right_size = helper(curr.right)
        
            if left_max < curr.val and right_min > curr.val:
                curr_size = 1 + left_size + right_size
                nonlocal max_size
                max_size = max(max_size, curr_size)
                return [min(left_min, curr.val), max(right_max, curr.val), curr_size]
            else:
                return [-inf, inf, -inf]
        
        max_size = 0
        helper(root)
        return max_size