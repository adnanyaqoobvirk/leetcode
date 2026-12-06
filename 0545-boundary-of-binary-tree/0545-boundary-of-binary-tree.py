# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def boundaryOfBinaryTree(self, root: Optional[TreeNode]) -> List[int]:
        if not root.left and not root.right:
            return [root.val]

        res = [root.val]

        if root.left:
            stack = [root.left]
            while stack:
                curr = stack.pop()

                if curr.right:
                    stack.append(curr.right)
                if curr.left:
                    stack.append(curr.left)
                if not curr.left and not curr.right:
                    break
                else:
                    res.append(curr.val)
        
        stack = [root]
        while stack:
            curr = stack.pop()

            if not curr.left and not curr.right:
                res.append(curr.val)

            if curr.right:
                stack.append(curr.right)
            if curr.left:
                stack.append(curr.left)

        if root.right:
            tmp = []
            stack = [root.right]
            while stack:
                curr = stack.pop()

                if curr.left:
                    stack.append(curr.left)
                if curr.right:
                    stack.append(curr.right)
                if not curr.left and not curr.right:
                    break
                else:
                    tmp.append(curr.val)
            res.extend(tmp[::-1])

        return res