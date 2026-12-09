class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        prevDiff = {}
        for i in range(len(nums)):
            diff = target - nums[i]
            if diff in prevDiff:
                return [prevDiff[diff], i]
            prevDiff[nums[i]] = i