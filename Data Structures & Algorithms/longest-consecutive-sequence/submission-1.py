class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        sort = sorted(nums)
        max_seq = 1
        seq = 1
        if len(nums) == 0:
            return 0
        for i in range(len(sort) - 1):
            print(sort[i], sort[i + 1])
            if sort[i] == sort[i + 1] - 1:
                print("seq")
                seq += 1
            elif sort[i] == sort[i + 1]:
                continue
            else:
                print("no seq")
                seq = 1
            if seq > max_seq:
                max_seq = seq
        return max_seq

            