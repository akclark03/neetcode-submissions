class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        s_counts = {}
        for s in strs:
            count = [0] * 26
            for c in s:
                count[ord(c) - ord('a')] += 1
            if tuple(count) in s_counts:
                s_counts[tuple(count)].append(s)
            else:
                s_counts[tuple(count)] = [s]
        return list(s_counts.values())