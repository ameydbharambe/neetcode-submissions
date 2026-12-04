class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:

        duplicateList = []
        numsLen = len(nums)


        for i in range(numsLen):
            if nums[i] in duplicateList:
                return True
            else:
                duplicateList.append(nums[i])
        return False
        