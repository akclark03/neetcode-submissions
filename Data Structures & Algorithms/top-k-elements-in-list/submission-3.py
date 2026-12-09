class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        counts = {}
        for num in nums:
            if num not in counts:
                counts[num] = 0
            counts[num] += 1
        counts = sorted(counts.items(), key=lambda x: x[1], reverse=True)
        print(counts)
        return [counts[i][0] for i in range(k)]