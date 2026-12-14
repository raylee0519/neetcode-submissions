class Solution:
    def evalRPN(self, tokens: List[str]) -> int:
        stack = []
        for i in tokens :
            if i in "+-*/" :
                a = int(stack.pop())
                b = int(stack.pop())
                if i == "+" :
                    c = a + b
                elif i == "-" :
                    c = b - a
                elif i == "*" :
                    c = a * b
                elif i == "/" :
                    c = b / a
                stack.append(c)
            else :
                stack.append(i)
        return int(stack[-1])