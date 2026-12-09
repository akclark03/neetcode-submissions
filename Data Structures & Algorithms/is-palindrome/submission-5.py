class Solution:
    def isPalindrome(self, s: str) -> bool:
        s = [c for c in "".join(s.split()).lower() if c.isalnum()]
        a = 0
        b = len(s) - 1

        while a < b:
            if not s[a].isalnum():
                a += 1
            if not s[b].isalnum():
                b -= 1
            if s[a] == s[b]:
                a += 1
                b -= 1
            else:
                return False
        return True
            