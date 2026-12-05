# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def maximumAverageSubtree(self, root: TreeNode | None) -> float:
        def helper(curr: TreeNode | None) -> Tuple[int, int]:
            if not curr:
                return 0, 0
            
            left_sum, left_count = helper(curr.left)
            right_sum, right_count = helper(curr.right)

            curr_sum = curr.val + left_sum + right_sum
            curr_count = left_count + right_count + 1
            curr_avg = curr_sum / curr_count
            
            nonlocal max_avg
            max_avg = max(max_avg, curr_avg)

            return curr_sum, curr_count
        
        max_avg = 0
        helper(root)
        return max_avg