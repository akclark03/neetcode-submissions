class Solution:
    def evalRPN(self, tokens: List[str]) -> int:
        stack = []
        for c in tokens:
            if c not in ["+","-","*","/"]:
                stack.append(int(c))
            else:
                a, b = stack.pop(), stack.pop()
                if c == "+":
                    stack.append(b + a)
                elif c == "-":
                    stack.append(b - a)
                elif c == "*":
                    stack.append(b * a)
                elif c == "/":
                    stack.append(int(b / a))
        return stack.pop()

