import heapq

class Solution:
    def trapRainWater(self, heightMap):

        if not heightMap or not heightMap[0]:
            return 0

        rows = len(heightMap)
        cols = len(heightMap[0])

        visited = set()
        heap = []

        # Add all boundary cells
        for r in range(rows):
            for c in range(cols):

                if r == 0 or c == 0 or r == rows-1 or c == cols-1:

                    heapq.heappush(heap, (heightMap[r][c], r, c))
                    visited.add((r, c))

        water = 0

        directions = [(0,1), (0,-1), (1,0), (-1,0)]

        while heap:

            height, r, c = heapq.heappop(heap)

            for dr, dc in directions:

                nr = r + dr
                nc = c + dc

                if 0 <= nr < rows and 0 <= nc < cols:

                    if (nr, nc) not in visited:

                        visited.add((nr, nc))

                        new_height = heightMap[nr][nc]

                        if new_height < height:
                            water += height - new_height

                        heapq.heappush(
                            heap,
                            (max(height, new_height), nr, nc)
                        )

        return water