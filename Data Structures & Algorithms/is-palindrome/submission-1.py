class Solution:
    def isPalindrome(self, s: str) -> bool:
        aux = ''
        for c in s:
            if c.isalnum():
                aux += c.lower()

        return aux == aux[::-1]
        