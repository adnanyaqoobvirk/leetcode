# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def closestKValues(self, root: TreeNode | None, target: float, k: int) -> list[int]:
        q = deque()
        stack = []
        while root or stack:
            if root:
                stack.append(root)
                root = root.left
            else:
                curr = stack.pop()
                q.append(curr.val)
                if len(q) > k:
                    if abs(q[-1] - target) > abs(q[0] - target):
                        q.pop()
                        break
                    q.popleft()
                root = curr.right
        return list(q)