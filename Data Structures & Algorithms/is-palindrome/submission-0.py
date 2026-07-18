class Solution:
    def isPalindrome(self, s: str) -> bool:
        # Need to remember that chal.isalnum()
        clean_str = ""
        for c in s:
            if c.isalnum():
                clean_str += c.lower()
        return clean_str == clean_str[::-1]