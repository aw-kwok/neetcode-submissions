class Solution:

    def encode(self, strs: List[str]) -> str:
        parts = []
        for s in strs:
            parts.append(str(len(s)))
            parts.append("#")
            parts.append(s)
        return "".join(parts)

    def decode(self, s: str) -> List[str]:
        l, r = 0, 0
        res = []
        while r < len(s):
            while s[r] != "#":
                r += 1
            str_len = int(s[l:r])
            l = r + 1
            r = l + str_len
            res.append(s[l:r])
            l = r
        
        return res