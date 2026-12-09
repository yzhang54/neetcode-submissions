class Solution:
    def fourSum(self, nums: List[int], target: int) -> List[List[int]]:
        
        nums.sort()
        res = []
        print(nums)
        for i in range(len(nums)-3):
            if i > 0 and nums[i] == nums[i-1]:
                continue 
            for j in range(i+1, len(nums)-2):
                if nums[j] == nums[j-1] and j-1 != i:
                    continue 

                left = j+1
                right = len(nums)-1
                while left < right:
                    while left < right and nums[left] == nums[left-1] and j != left-1:
                        left += 1
                        print(left)
                    while left < right and right < len(nums)-1 and nums[right] == nums[right+1]:            
                        print(right)
                        right -= 1

                    if not left < right:
                        break

                    curSum = nums[left] + nums[right] + nums[i] + nums[j]
                    if curSum == target:
                        print()
                        res.append([nums[i], nums[j], nums[left], nums[right]])
                        right -= 1
                    elif curSum < target:
                        left += 1
                    else:
                        right -= 1

        
        return res
