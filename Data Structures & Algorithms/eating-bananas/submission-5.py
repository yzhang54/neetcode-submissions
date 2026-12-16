class Solution:
    def minEatingSpeed(self, piles: List[int], h: int) -> int:
        left, right = 1, max(piles)
        res = None
        
        def hours(k):

            totalHours = 0

            for pile in piles:
                totalHours += math.ceil(pile/k)

            return totalHours

        # FFFFTTT. first true slow - fast 
        while left <= right:
            mid = (left+right)//2

            # slow: false 
            if hours(mid) > h:
                left = mid + 1
            else:
                res = mid
                right = mid - 1

        return res
