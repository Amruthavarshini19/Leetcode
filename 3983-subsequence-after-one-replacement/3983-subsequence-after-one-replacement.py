class Solution(object):
    def canMakeSubsequence(self, s, t):
        n = len(s)
        m = len(t)
        left = [-1] * n
        right = [m] * n
        j = 0
        for i in range(n):
            while j < m and s[i] != t[j]:
                j += 1
            if j == m:
                break
            left[i] = j
            j += 1
        if n == 0 or left[n - 1] != -1:
            return True
        j = m - 1
        for i in range(n - 1, -1, -1):
            while j >= 0 and s[i] != t[j]:
                j -= 1
            if j < 0:
                break
            right[i] = j
            j -= 1
        for i in range(n):
            L = -1 if i == 0 else left[i - 1]
            R = m if i == n - 1 else right[i + 1]
            prefix_valid = (i == 0 or L != -1)
            suffix_valid = (i == n - 1 or R != m)
            if prefix_valid and suffix_valid and L + 1 < R:
                return True
        return False

        