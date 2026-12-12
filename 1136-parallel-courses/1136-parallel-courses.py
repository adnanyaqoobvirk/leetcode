class Solution:
    def minimumSemesters(self, n: int, relations: list[list[int]]) -> int:
        graph = defaultdict(list)
        indegrees = {}
        for src, dst in relations:
            graph[src].append(dst)
            indegrees[dst] = indegrees.get(dst, 0) + 1
        
        q = [course for course in range(1, n + 1) if indegrees.get(course, 0) == 0]
        count = 0
        semesters = 0
        while q:
            semesters += 1
            nq = []
            for course in q:
                count += 1

                for nei in graph[course]:
                    indegrees[nei] -= 1

                    if indegrees[nei] == 0:
                        nq.append(nei)
            q = nq
        return -1 if count != n else semesters 
