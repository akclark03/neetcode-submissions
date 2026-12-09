class Solution:
    def generateParenthesis(self, n: int) -> List[str]:
        stack = []
        res = []
        openN, closeN = 0, 0
        
        def generate(openN, closeN):
            if openN == closeN == n:
                res.append("".join(stack))
                return
            if openN < n:
                stack.append("(")
                generate(openN + 1, closeN)
                stack.pop()
            if closeN < openN:
                stack.append(")")
                generate(openN, closeN + 1)
                stack.pop()
        generate(0, 0)
        return res
