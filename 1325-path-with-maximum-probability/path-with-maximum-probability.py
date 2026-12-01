import heapq

class Solution:
    def maxProbability(self, n, edges, succProb, start, end):

        graph = [[] for _ in range(n)]

        # Build graph
        for i in range(len(edges)):
            u = edges[i][0]
            v = edges[i][1]
            p = succProb[i]

            graph[u].append((v, p))
            graph[v].append((u, p))

        # Probability array
        prob = [0.0] * n
        prob[start] = 1.0

        # Max heap using negative probability
        pq = [(-1.0, start)]

        while pq:
            curr_prob, node = heapq.heappop(pq)
            curr_prob = -curr_prob

            if curr_prob < prob[node]:
                continue

            if node == end:
                return curr_prob

            for neighbor, edge_prob in graph[node]:

                new_prob = curr_prob * edge_prob

                if new_prob > prob[neighbor]:
                    prob[neighbor] = new_prob
                    heapq.heappush(pq, (-new_prob, neighbor))

        return 0.0