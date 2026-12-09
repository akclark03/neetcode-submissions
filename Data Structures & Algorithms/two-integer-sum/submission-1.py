class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        num_set = set(nums)
        for i in range(len(nums)):
            x = target - nums[i]
            if x in num_set:
                for j in range(len(nums)):
                    if x == nums[j] and i != j:
                        return [i,j]
        return []