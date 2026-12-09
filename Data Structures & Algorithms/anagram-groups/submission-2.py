class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        groups = {}
        for s in strs:
            count = [0] * 26
            for c in s:
                count[ord('a') - ord(c)] += 1
            if tuple(count) not in groups:
                groups[tuple(count)] = [s]
            else:
                groups[tuple(count)].append(s)
        return [val for val in groups.values()]