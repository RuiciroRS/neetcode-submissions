class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        count_dict = {}
        for c in s:
            if c not in count_dict:
                count_dict[c] = 1
            else:
                count_dict[c] += 1
        
        for c in t:
            if c not in count_dict:
                return False
            count_dict[c] -= 1
        
        for key in count_dict:
            if count_dict[key] > 0:
                return False
        
        return True