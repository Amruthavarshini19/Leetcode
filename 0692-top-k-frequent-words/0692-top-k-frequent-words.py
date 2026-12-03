class Solution(object):
    def topKFrequent(self, words, k):
        f = Counter(words)
        h = []
        for word, c in f.items():
            heapq.heappush(h, (-c,word))
        r = []
        for i in range(k):
            r.append(heapq.heappop(h)[1])
        return r


        