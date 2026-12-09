class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        str_counts = {}
        for s in strs:
            count = [0] * 26
            for c in s:
                count[ord('a') - ord(c)] += 1
            if tuple(count) not in str_counts:
                str_counts[tuple(count)] = [s]
            else:
                str_counts[tuple(count)].append(s)
        return [v for v in str_counts.values()]