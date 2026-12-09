class Solution:
    def removeElement(self, nums: List[int], val: int) -> int:
        new = [i for i in nums if i != val]
        nums[:len(new)] = new
        return len(new)