class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        num_set = set(nums)
        res = 0
        for i in range(len(nums)):
            if nums[i] - 1 not in num_set:
                length = 1
                while nums[i] + length in num_set:
                    length += 1
                res = max(res, length)
        return res