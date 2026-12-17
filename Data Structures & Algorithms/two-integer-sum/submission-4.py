class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
       #if the numbers added to gether add up to the answer get the indexs
        #hash map maps value to index
   #do 4- value,
   # if answer exists in hash map return true
        prevMap = {}

        for i, n in enumerate(nums):
                diff = target - n
                if diff in prevMap:
                    return [prevMap[diff], i]
                prevMap[n] = i
        return
    