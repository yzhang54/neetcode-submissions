class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        
        seen = set()
        for num in nums:
            seen.add(num)
        
        res = 0
        for i in range(len(nums)):
            current = nums[i]
            if current - 1 not in seen:
                while current in seen:
                    current += 1
            
            res = max(res, current - nums[i])
        
        return res