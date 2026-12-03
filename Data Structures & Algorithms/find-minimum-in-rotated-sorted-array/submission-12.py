class Solution:
    def findMin(self, nums: List[int]) -> int:
        l = 0
        r = len(nums) - 1
        mins = nums[r]

        # [23451]
        # [12345]
        # [45123]
        while l <= r:

            if nums[l] < nums[r]:
                mins = min(mins, nums[l])
                break
            m = (r + l) // 2
    
            mins = min(mins, nums[m])
            if nums[m] >= nums[l]:
                l = m + 1
            else:
                r = m - 1

        return mins
