class Solution(object):
    def kthSmallest(self, matrix, k):
        n = len(matrix)
        h = []
        for i in range(n):
            heapq.heappush(h, (matrix[i][0], i , 0))
        for _ in range(k):
            val, i, j = heapq.heappop(h)
            if j+1<len(matrix[0]):
                heapq.heappush(h, (matrix[i][j+1], i, j+1))
        return val       