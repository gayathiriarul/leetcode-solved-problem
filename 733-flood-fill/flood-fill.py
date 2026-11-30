from collections import deque

class Solution:
    def floodFill(self, image, sr, sc, color):
        old_color = image[sr][sc]

        if old_color == color:
            return image

        queue = deque([(sr, sc)])
        image[sr][sc] = color

        directions = [(1, 0), (-1, 0), (0, 1), (0, -1)]

        while queue:
            r, c = queue.popleft()

            for dr, dc in directions:
                nr = r + dr
                nc = c + dc

                if (0 <= nr < len(image) and
                    0 <= nc < len(image[0]) and
                    image[nr][nc] == old_color):

                    image[nr][nc] = color
                    queue.append((nr, nc))

        return image