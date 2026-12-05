# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def longestConsecutive(self, root: TreeNode | None) -> int:
        def helper(curr: TreeNode | None) -> int:
            if not curr:
                return 0
            
            left = 0
            if curr.left:
                left = helper(curr.left)
                if curr.left.val - curr.val != 1:
                    left = 0
            
            right = 0
            if curr.right:
                right = helper(curr.right)
                if curr.right.val - curr.val != 1:
                    right = 0

            res = 1 + max(left, right)

            nonlocal max_seq
            max_seq = max(max_seq, res)
            
            return res
    
        max_seq = 0
        helper(root)
        return max_seq
            