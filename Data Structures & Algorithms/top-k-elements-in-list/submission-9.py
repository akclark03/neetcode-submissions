class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        buckets = [[] for _ in range(len(nums))]
        counts = {}
        for num in nums:
            counts[num] = 1 + counts.get(num, 0)
        for num in counts.keys():
            buckets[counts[num] - 1].append(num)
        res = []
        i = len(buckets) - 1
        while len(res) < k:
            res += buckets[i]
            i -= 1
        return res