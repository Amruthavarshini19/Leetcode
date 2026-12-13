class Solution(object):
    def replaceDigits(self, s):
        result = list(s)
        for i in range(1, len(s), 2):
            result[i] = chr(ord(s[i - 1]) + int(s[i]))
        return ''.join(result)
        