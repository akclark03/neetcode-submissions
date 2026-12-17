import collections

class Solution:
    def isPalindrome(self, s: str) -> bool:
        forward = [ch.lower() for ch in s if ch.isalnum()]
        backward = list(reversed(forward))
        while len(forward) > 0:
            if forward.pop() != backward.pop():
                return False
        return True

