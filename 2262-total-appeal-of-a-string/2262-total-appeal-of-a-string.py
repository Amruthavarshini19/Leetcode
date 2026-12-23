class Solution(object):
    def appealSum(self, s):
        last = {}
        curr = 0
        ans = 0
        for i in range(len(s)):
            ch = s[i]
            prev = last.get(ch, -1)
            curr += i - prev
            ans += curr
            last[ch] = i
        return ans
        