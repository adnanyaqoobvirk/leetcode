class Solution:
    def resultingString(self, s: str) -> str:
        valids = {1, 25}
        stack = []
        for c in s:
            if stack and abs(ord(stack[-1]) - ord(c)) in valids:
                stack.pop()
            else:
                stack.append(c)
        return "".join(stack)