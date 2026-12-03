class Solution:
    def search(self, nums: List[int], target: int) -> int:
        low = 0
        up = len(nums)-1
        while low <= up:
            index = (low+up)//2
            if nums[index] == target:
                return index
            elif nums[index] < target:
                low = index + 1
            elif nums[index] > target:
                up = index - 1










        return -1
        