class Solution(object):
    def minDeletion(self, s, k):
        freq = {}
        for ch in s:
            freq[ch] = freq.get(ch, 0) + 1
        if len(freq) <= k:
            return 0
        arr = sorted(freq.values())
        deletions = 0
        extra = len(arr) - k
        for i in range(extra):
            deletions += arr[i]
        return deletions
        