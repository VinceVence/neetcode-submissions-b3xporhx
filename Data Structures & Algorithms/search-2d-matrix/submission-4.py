class Solution:
    def searchMatrix(self, matrix: List[List[int]], target: int) -> bool:
        l_out = 0
        r_out = len(matrix) - 1

        while l_out <= r_out:
            mid = (r_out + l_out) // 2
            
            if target < matrix[mid][0]:
                r_out = mid - 1
            elif target > matrix[mid][-1]:
                l_out = mid + 1
            else:
                l = 0
                r = len(matrix[mid]) - 1

                while l <= r:
                    m = (r + l) // 2
                    if target < matrix[mid][m]:
                        r = m - 1
                    elif target > matrix[mid][m]:
                        l = m + 1
                    else:
                        return True
                return False
        return False

