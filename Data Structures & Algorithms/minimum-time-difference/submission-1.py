class Solution:
    def findMinDifference(self, timePoints: List[str]) -> int:
        timePoints = sorted([int(time[:2]) * 60 + int(time[-2:]) for time in timePoints])
        # turn the first timestamp into tomorrow's timestamp (+1440), then subtract the last timestamp to get the wrap-around gap
        res = 1440 + timePoints[0] - timePoints[-1]
        for i in range(1, len(timePoints)):
            res = min(res, timePoints[i] - timePoints[i - 1])
            if res == 0:
                return res
        return res
