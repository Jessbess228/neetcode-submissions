class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        
        hash1 = defaultdict(int)

        for i in range(len(nums)):
            remainder = target - nums[i]

            if remainder in hash1:
                return [hash1[remainder], i]
            
            hash1[nums[i]] = i


            

