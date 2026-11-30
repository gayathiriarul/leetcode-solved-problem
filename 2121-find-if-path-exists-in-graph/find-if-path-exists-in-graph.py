class Solution:
    def validPath(self, n: int, edges: list[list[int]], source: int, destination: int) -> bool:
    
        graph = [[] for _ in range(n)]

        for a, b in edges:
            graph[a].append(b)
            graph[b].append(a)

        visited = set()
        queue = [source]
        visited.add(source)

        while queue:
            node = queue.pop(0)

            if node == destination:
                return True

            for neighbor in graph[node]:
                if neighbor not in visited:
                    visited.add(neighbor)
                    queue.append(neighbor)

        return False   