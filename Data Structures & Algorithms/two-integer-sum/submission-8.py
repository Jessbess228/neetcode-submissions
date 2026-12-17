class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        if len(nums) < 2:
            return []
        keptnumbers = {}
        for i in range(len(nums)):
            print(keptnumbers)
            if target - nums[i] in keptnumbers:
                return [keptnumbers[target - nums[i]], i]
            keptnumbers[nums[i]] = i
            
