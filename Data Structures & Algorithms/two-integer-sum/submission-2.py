class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        length = len(nums)
        for i in range(length):
            expected = target - nums[i]
            if (expected in nums and i != nums.index(expected)):
                return [min(i, nums.index(expected)), max(i, nums.index(expected))]        