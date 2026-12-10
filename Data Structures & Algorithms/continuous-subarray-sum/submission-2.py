class Solution:
    def checkSubarraySum(self, nums: List[int], k: int) -> bool:
        # edge cases: 1. empty 2. 0 

        # sum[i-j] -> prefix[j] - prefix[i-1]
        # 记一下这个数学公式，其实我不理解这个 prefix[j]/k == prefix[i-1]/k
        if len(nums) <= 1:
            return False

        prefix = {0:-1} # mod: index
        curSum = 0
        for i in range(len(nums)):
            num = nums[i]
            curSum += num
            if curSum % k in prefix and i - prefix[curSum % k] >=2:
                return True

            prefix[curSum % k] = min(i,prefix.get(curSum % k, float("inf")))
        
        return False
