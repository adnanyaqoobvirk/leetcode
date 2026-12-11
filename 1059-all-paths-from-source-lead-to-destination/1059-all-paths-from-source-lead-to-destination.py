class Solution:
    def leadsToDestination(self, n: int, edges: list[list[int]], source: int, destination: int) -> bool:
        def helper(curr: int) -> bool:
            if seen[curr] == GRAY:
                return False
            
            if seen[curr] == BLACK:
                return True
            
            if not graph[curr] and curr != destination:
                return False
            
            seen[curr] = GRAY

            for nei in graph[curr]:
                if not helper(nei):
                    return False

            seen[curr] = BLACK
            return True
        
        GRAY = 1
        BLACK = 2

        graph = defaultdict(list)
        for src, dst in edges:
            graph[src].append(dst)
        
        seen = defaultdict(int)

        return helper(source)
