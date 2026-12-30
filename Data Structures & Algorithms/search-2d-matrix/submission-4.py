class Solution:
    def searchMatrix(self, matrix: List[List[int]], target: int) -> bool:
        l, r = 0, len(matrix) - 1
        while l <= r:
            mid = (l + r) // 2
            if matrix[mid][0] > target:
                r = mid - 1
            elif matrix[mid][-1] < target:
                l = mid + 1
            else:
                break

        if l > r:
            return False
        l, r = 0, len(matrix[mid]) - 1
        while l <= r:
            mid2 = (l + r) // 2
            if matrix[mid][mid2] > target:
                r = mid2 - 1
            elif matrix[mid][mid2] < target:
                l = mid2 + 1
            else:
                return True
        return False