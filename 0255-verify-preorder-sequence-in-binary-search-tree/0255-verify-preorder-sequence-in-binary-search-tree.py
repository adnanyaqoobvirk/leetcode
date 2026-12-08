class Solution:
    def verifyPreorder(self, preorder: list[int]) -> bool:
        stack = []
        minLimit = -inf

        for num in preorder:
            while stack and stack[-1] < num:
                minLimit = stack.pop()
            
            if num <= minLimit:
                return False
            
            stack.append(num)
        return True