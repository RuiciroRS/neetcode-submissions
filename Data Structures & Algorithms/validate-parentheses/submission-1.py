class Solution:
    def isValid(self, s: str) -> bool:
        validationStack = []
        validationDict = {')': '(', '}':'{', ']': '['}
        for c in s:
            if c in '([{':
                validationStack.append(c)
            else:
                if len(validationStack) > 0 and validationStack[-1] == validationDict[c]:
                    validationStack.pop()
                else:
                    return False
        
        return len(validationStack) == 0