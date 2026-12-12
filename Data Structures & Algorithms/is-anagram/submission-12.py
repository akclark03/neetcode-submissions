class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        if len(s) != len(t):
            return False  
        counts = {s: dict(), t: dict()}
        for char in s:
            if char not in counts[s]:
                counts[s][char] = 0
            counts[s][char] += 1
        for char in t:
            if char not in counts[t]:
                counts[t][char] = 0
            counts[t][char] += 1
        return counts[s] == counts[t]