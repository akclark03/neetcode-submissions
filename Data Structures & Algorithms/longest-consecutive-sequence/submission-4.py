class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        if len(nums) == 0 or len(nums) == 1:
            return len(nums)
        res, count = 0, 1
        num_set = set(nums)
        for num in nums:
            if num - 1 not in num_set:
                count = 1
                while num + count in num_set:
                    count += 1
            res = max(res, count)
        return res
