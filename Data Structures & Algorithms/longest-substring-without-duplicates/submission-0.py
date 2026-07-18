class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        if len(s) <= 1:
            return len(s)
        
        left, right = 0, 0
        char_count = {}
        max_len = 0
        while right < len(s):
            if s[right] in char_count:
                char_count[s[right]] += 1
            else:
                char_count[s[right]] = 1
            
            while char_count[s[right]] > 1:
                char_count[s[left]] -= 1
                left += 1
            
            max_len = max(max_len, (right - left) + 1)
            right += 1
        
        return max_len
        