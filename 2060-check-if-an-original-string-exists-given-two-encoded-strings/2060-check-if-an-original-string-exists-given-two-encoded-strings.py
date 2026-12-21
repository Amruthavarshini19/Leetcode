
class Solution(object):
    def possiblyEquals(self, s1, s2):
        n = len(s1)
        m = len(s2)

        dp = {}

        def dfs(i, j, diff):

            if (i, j, diff) in dp:
                return dp[(i, j, diff)]

            if i == n and j == m:
                return diff == 0

            # Read numbers from s1
            if i < n and s1[i].isdigit():

                num = 0

                for k in range(i, min(i + 3, n)):
                    if not s1[k].isdigit():
                        break

                    num = num * 10 + int(s1[k])

                    if dfs(k + 1, j, diff + num):
                        dp[(i, j, diff)] = True
                        return True

            # Read numbers from s2
            if j < m and s2[j].isdigit():

                num = 0

                for k in range(j, min(j + 3, m)):
                    if not s2[k].isdigit():
                        break

                    num = num * 10 + int(s2[k])

                    if dfs(i, k + 1, diff - num):
                        dp[(i, j, diff)] = True
                        return True

            # Consume unmatched characters
            if diff > 0 and j < m and s2[j].isalpha():

                if dfs(i, j + 1, diff - 1):
                    dp[(i, j, diff)] = True
                    return True

            elif diff < 0 and i < n and s1[i].isalpha():

                if dfs(i + 1, j, diff + 1):
                    dp[(i, j, diff)] = True
                    return True

            # Match two letters
            elif diff == 0 and i < n and j < m:

                if s1[i].isalpha() and s2[j].isalpha():

                    if s1[i] == s2[j]:

                        if dfs(i + 1, j + 1, 0):
                            dp[(i, j, diff)] = True
                            return True

            dp[(i, j, diff)] = False
            return False

        return dfs(0, 0, 0)
        