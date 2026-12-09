class Solution(object):
    def matchReplacement(self, s, sub, mappings):
        mapping = {}
        for old, new in mappings:
            if old not in mapping:
                mapping[old] = set()
            mapping[old].add(new)
        n = len(s)
        m = len(sub)
        for i in range(n - m + 1):
            match = True
            for j in range(m):
                s_char = s[i + j]
                sub_char = sub[j]
                if s_char == sub_char:
                    continue
                if sub_char not in mapping or s_char not in mapping[sub_char]:
                    match = False
                    break
            if match:
                return True
        return False
        