class Solution:

    def encode(self, strs: List[str]) -> str:
        s = ''
        for i in strs:
            l = len(i)
            s = s + str(l) + '#' + i
        return s

    def decode(self, s: str) -> List[str]:
        strs = []
        i, j = 0, 1
        while j < len(s):
            if s[j] == '#':
                l = int(s[i:j])
                strs.append(s[j+1:j+1+l])
                i = j + 1 + l
                j = j + 1 + l
            j = j + 1

        return strs