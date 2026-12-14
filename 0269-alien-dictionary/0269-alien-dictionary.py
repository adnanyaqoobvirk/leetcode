class Solution:
    def alienOrder(self, words: List[str]) -> str:
        indegrees = defaultdict(int)
        graph = defaultdict(list)
        chars = {c for word in words for c in word}
        for i in range(1, len(words)):
            for pos in range(len(words[i])):
                if len(words[i - 1]) > pos and words[i - 1][pos] != words[i][pos]:
                    graph[words[i - 1][pos]].append(words[i][pos])
                    indegrees[words[i][pos]] += 1
                    break
            else:
                if len(words[i - 1]) > len(words[i]):
                    return ""
            
        res = []
        q = [c for c in chars if indegrees[c] == 0]
        while q:
            nq = []
            
            for src in q:
                res.append(src)
                
                for dst in graph[src]:
                    indegrees[dst] -= 1
                    
                    if indegrees[dst] == 0:
                        nq.append(dst)
            q = nq
        
        return "" if len(res) != len(chars) else "".join(res)