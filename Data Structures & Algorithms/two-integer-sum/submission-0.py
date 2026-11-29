class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:

        seen = {}
        for index, num in enumerate(nums):
            findVal = target - num
            
            if findVal in seen:
                return [seen[findVal], index]
            
            seen[num] = index

        return []