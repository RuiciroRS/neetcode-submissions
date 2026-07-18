class Solution:
    """
    We enconde in the following way
    [Hello, World]
    *5*Hello*5*World *starts num; *closes num (Because we always begin with this there's no issue)
    """

    def encode(self, strs: List[str]) -> str:
        res = ""
        for s in strs:
            size = str(len(s))
            res = res + "*" + size + "*" + s
        
        return res

    def decode(self, s: str) -> List[str]:
        res = []
        curr_pos = 0
        while curr_pos < len(s):
            curr_count = 0
            if s[curr_pos] == "*":
                curr_limiter = curr_pos + 1
                curr_length = ""
                while s[curr_limiter] != "*":
                    curr_length += s[curr_limiter]
                    curr_limiter += 1
                start = curr_limiter + 1
                end = start + int(curr_length)
                res.append(s[start: end])
                curr_pos = end
            else:
                curr_pos += 1
        return res
