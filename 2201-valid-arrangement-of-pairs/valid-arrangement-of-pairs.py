class Solution:
    def validArrangement(self, pairs):
        graph = {}
        degree = {}
        for u, v in pairs:
            graph.setdefault(u, []).append(v)
            degree[u] = degree.get(u, 0) + 1
            degree[v] = degree.get(v, 0) - 1
        start = pairs[0][0]
        for node in degree:
            if degree[node] == 1:
                start = node
                break
        result = []
        def dfs(node):
            while graph.get(node):
                nxt = graph[node].pop()
                dfs(nxt)
            result.append(node)
        dfs(start)
        result.reverse()
        return [[result[i], result[i+1]]
                for i in range(len(result)-1)]
