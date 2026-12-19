class Solution:
    def isPrefixString(self, s: str, words: list[str]) -> bool:
        i = 0
        m = len(s)
        for word in words:
            for c in word:
                if i >= m or s[i] != c:
                    return False

                i += 1
            if i >= m:
                break
        return i >= m