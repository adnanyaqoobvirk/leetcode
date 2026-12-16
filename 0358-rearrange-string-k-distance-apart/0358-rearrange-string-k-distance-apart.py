class Solution:
    def rearrangeString(self, s: str, k: int) -> str:
        if k <= 1:
            return s

        h = [(-count, c) for c, count in Counter(s).items()]
        heapify(h)
        q = deque()
        res = []
        for i in range(len(s)):
            while q and q[0][2] + k <= i:
                c, count, idx = q.popleft()
                heappush(h, (count, c))
            if not h:
                return ""
            count, c = heappop(h)
            res.append(c)
            if count < -1:
                q.append((c, count + 1, i))
        return "".join(res)