class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:

        numsCount = {}
        numsLen = len(nums)

        for i in range(numsLen):
            numsCount[nums[i]] = 0
        
        for i in range(numsLen):
            numsCount[nums[i]] += 1
            if (numsCount[nums[i]] > 1):
                return True
        return False