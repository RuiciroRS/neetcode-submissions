class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        all_anagrams = {}
        res = []

        for s in strs:
            sorted_str = ''.join(sorted(s))
            if sorted_str in all_anagrams:
                all_anagrams[sorted_str].append(s)
            else:
                all_anagrams[sorted_str] = [s]

        for anagram in all_anagrams:
            res.append(all_anagrams[anagram])

        return res