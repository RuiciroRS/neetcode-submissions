class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        anagrams = dict()
        for s in strs:
            curr_s = "".join(sorted(s))
            if curr_s in anagrams:
                anagrams[curr_s].append(s)
            else:
                anagrams[curr_s] = [s]
        
        res = []
        for a in anagrams:
            res.append(anagrams[a])
        
        return res