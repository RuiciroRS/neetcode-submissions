class Solution:
    def isValid(self, s: str) -> bool:
        closed_dict = {'}': '{', ')': '(', ']': '['}
        aux_stack = []
        for elem in s:
            if elem in '([{':
                aux_stack.append(elem)
            else:
                # 2 checks, first no elem then false, second if its different
                if not aux_stack:
                    return False
                if aux_stack[-1] != closed_dict[elem]:
                    return False
                aux_stack.pop()

        return not aux_stack