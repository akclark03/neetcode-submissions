class Solution:
    def carFleet(self, target: int, position: List[int], speed: List[int]) -> int:
        cars = [(position[i], speed[i]) for i in range(len(position))]
        cars = sorted(cars, reverse=True)
        stack = []
        fleets = 0
        for i in range(len(cars)):
            time = (target - cars[i][0]) / cars[i][1]
            if len(stack) == 0 or time > stack[-1]:
                fleets += 1
                stack.append(time)
                
        return fleets