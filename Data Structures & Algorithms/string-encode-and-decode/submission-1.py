class Solution:
    #The real question is how do we make sure that i can tell where the separation lies
    # My first thought would be to literally include a specific division passphrase
    def encode(self, strs: List[str]) -> str:
        
        res = ""
        for s in strs:
            res += str(len(s)) + "@" + s

        return res

    def decode(self, s: str) -> List[str]:
        res = []
        i = 0
        
        while i < len(s):
            j = i
            while s[j] != "@":
                j += 1
            length = int(s[i:j])
            i = j + 1
            j = i + length
            res.append(s[i:j])
            i = j
        
        return res
        
        return s.split(delimiter)