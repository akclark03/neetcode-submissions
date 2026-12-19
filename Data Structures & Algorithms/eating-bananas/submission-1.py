class Solution:
    def minEatingSpeed(self, piles: List[int], h: int) -> int:
        min_k = max(piles) + 1
        l, r = 1, max(piles)
        while l <= r:
            k = (l + r) // 2
            time = 0
            for i in range(len(piles)):
                time += (piles[i] + k - 1) // k
            if time > h:
                l = k + 1
            else:
                r = k - 1
                if k < min_k:
                    min_k = k
        return min_k