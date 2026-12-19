class Solution:
    def isValid(self, s: str) -> bool:
        if len(s) % 2 == 1:
            return False
        stack = []
        for ch in s:
            if ch in set(['(','{','[']):
                stack.append(ch)
            else:
                if len(stack) == 0:
                    return False
                match stack.pop():
                    case '(':
                        if ch != ')':
                            return False
                    case '{':
                        if ch != '}':
                            return False
                    case '[':
                        if ch != ']':
                            return False
        return len(stack) == 0
                