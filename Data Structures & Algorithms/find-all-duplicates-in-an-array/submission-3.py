class Solution:
    def findDuplicates(self, nums: List[int]) -> List[int]:
        res = []

        for i in range(len(nums)):
            num = abs(nums[i])
            # when we have seen the number before
            if nums[num-1] < 0:
                res.append(abs(num))
            else:
                nums[num-1] = -nums[num-1]

        # print(nums)
        return res

