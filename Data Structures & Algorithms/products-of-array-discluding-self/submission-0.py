class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        x = []
        for i in range(len(nums)):
            a = 1
            for j, n in enumerate(nums):
                if j != i:
                    a *= n
            x.append(a)
        return x