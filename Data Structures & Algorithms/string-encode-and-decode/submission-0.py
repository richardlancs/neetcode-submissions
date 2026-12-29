class Solution:
    def encode(self, strs: List[str]) -> str:
        h = []
        for s in strs:
            h.append(str(len(s)) + "#" + s)
        return "".join(h)
    def decode(self, s: str) -> List[str]:
        decoded = []
        i = 0
        while i < len(s):
            mark = s.index("#", i)
            n = int(s[i:mark])
            j = mark + 1
            decoded.append(s[j:j + n])
            i = j + n
        return decoded