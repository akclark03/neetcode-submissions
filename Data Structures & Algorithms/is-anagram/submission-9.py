class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        countS, countT = [0] * 26, [0] * 26
        for c in s:
            countS[ord('a') - ord(c)] += 1
        for c in t:
            countT[ord('a') - ord(c)] += 1
        return countS == countT