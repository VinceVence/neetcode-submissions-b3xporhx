class Solution:
    def minEatingSpeed(self, piles: List[int], h: int) -> int:
        l = 1
        r = max(piles)
        res = r

        while l <= r:
            
            m = (r + l) // 2
            cnt = 0 
            for p in piles:
                cnt += math.ceil(p / m)
            
            if cnt > h:
                l = m + 1
            else:
                res = min(res, m)
                r = m - 1
        return res
        