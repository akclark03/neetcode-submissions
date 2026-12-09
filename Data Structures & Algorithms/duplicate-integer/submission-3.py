class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        num_set = set(nums)
        return True if len(list(num_set)) != len(nums) else False
        