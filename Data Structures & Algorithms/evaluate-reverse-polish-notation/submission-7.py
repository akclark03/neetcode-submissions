class Solution:
    def evalRPN(self, tokens: List[str]) -> int:
        stack = []
        for i in range(len(tokens)):
            match tokens[i]:
                case '+':
                    o2 = stack.pop()
                    o1 = stack.pop()
                    stack.append(o1 + o2)
                case '-':
                    o2 = stack.pop()
                    o1 = stack.pop()
                    stack.append(o1 - o2)
                case '*':
                    o2 = stack.pop()
                    o1 = stack.pop()
                    stack.append(o1 * o2)
                case '/':
                    o2 = stack.pop()
                    o1 = stack.pop()
                    stack.append(int(o1 / o2))
                case _:
                    stack.append(int(tokens[i]))
        return stack[-1]