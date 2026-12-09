class Solution:
    def numSubarrayProductLessThanK(self, nums: List[int], k: int) -> int:
        
        if k  <= 1:
            return 0
            
        left = 0
        curProduct = 1
        res = 0
        for right in range(len(nums)):
            curProduct *= nums[right]
            # this line should make the window valid, not sure when k = 0, how to deal with this, i am thinking doing another check before adding the res, but i don't think this way is right 
            while curProduct >= k:
                curProduct //= nums[left]
                left += 1


            res += (right-left+1)

        return res