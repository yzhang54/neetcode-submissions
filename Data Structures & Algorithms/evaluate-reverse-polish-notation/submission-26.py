class Solution:
    def evalRPN(self, tokens: List[str]) -> int:
        stack = []

        for token in tokens:
            tmp = 0
            if token == "+":
                first = stack.pop()
                second = stack.pop()
                tmp = first + second 
                stack.append(tmp)
            elif token == "-":
                second = stack.pop()
                first =  stack.pop()
                tmp = first - second
                stack.append(tmp)
            elif token == "*":
                first = stack.pop()
                second = stack.pop()
                tmp = second * first
                stack.append(tmp)
            elif token == "/":
                second = stack.pop()
                first =  stack.pop()
                tmp = int(first / second )
                stack.append(tmp)
            else:
                stack.append(int(token))

        return stack[-1]