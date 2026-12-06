class Solution(object):
    def validArrangement(self, pairs):
        graph = {}
        indegree = {}
        outdegree = {}
        for u, v in pairs:
            if u not in graph:
                graph[u] = []
            graph[u].append(v)
            outdegree[u] = outdegree.get(u, 0) + 1
            indegree[v] = indegree.get(v, 0) + 1
        start = pairs[0][0]
        for node in outdegree:
            if outdegree[node] - indegree.get(node, 0) == 1:
                start = node
                break
        stack = [start]
        path = []
        while stack:
            node = stack[-1]
            if graph.get(node):
                next_node = graph[node].pop()
                stack.append(next_node)
            else:
                path.append(stack.pop())
        path.reverse()
        result = []
        for i in range(len(path) - 1):
            result.append([path[i], path[i + 1]])
        return result

        