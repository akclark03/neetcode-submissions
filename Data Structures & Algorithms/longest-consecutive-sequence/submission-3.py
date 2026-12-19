class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        if len(nums) == 0 or len(nums) == 1:
            return len(nums)
        max_count, count = 1, 1
        idxs = set(nums)
        for num in nums:
            if num - 1 in idxs:
                continue
            next_num = num + 1
            while next_num in idxs:
                count += 1
                next_num += 1
            if count > max_count:
                max_count = count
            count = 1
        return max_count