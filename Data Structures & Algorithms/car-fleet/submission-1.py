class Solution:
    def carFleet(self, target: int, position: List[int], speed: List[int]) -> int:
        cars = [(position[i], speed[i]) for i in range(len(position))]
        cars = sorted(cars, reverse=True)
        max_time = 0
        fleets = 0
        for i in range(len(cars)):
            time = (target - cars[i][0]) / cars[i][1]
            if time > max_time:
                fleets += 1
                max_time = time
                
        return fleets