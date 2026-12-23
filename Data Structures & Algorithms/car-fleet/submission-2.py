class Solution:
    def carFleet(self, target: int, position: List[int], speed: List[int]) -> int:
        max_time = 0
        fleets = 0
        for p, s in sorted(list(zip(position, speed)), reverse=True):
            time = (target - p) / s
            if time > max_time:
                fleets += 1
                max_time = time
        return fleets