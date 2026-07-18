class Solution:
    def performOperation(self, left, right, symbol):
        if symbol == "+":
            return left + right
        elif symbol == "-":
            return left - right
        elif symbol == "/":
            return int(left/right)
        else:
            return left * right

    def evalRPN(self, tokens: List[str]) -> int:
        if len(tokens) == 1:
            return tokens[0]

        operations_stack = []
        for token in tokens:
            if token in "+-/*":
                #As operations are always valid we can skip further checks, but relevant 
                #to keep in mind
                right = operations_stack.pop()
                left = operations_stack.pop()
                operations_stack.append(self.performOperation(int(left), int(right), token))
            else:
                operations_stack.append(token)
        

        return operations_stack[-1]