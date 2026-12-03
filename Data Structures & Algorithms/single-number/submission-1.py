class Solution:
    def singleNumber(self, nums: List[int]) -> int:
        nums.sort()
        print(nums)
        length = len(nums)
        number = -10001

        if length == 1:
            return nums[0]
        for i in range(length):
            if i == 0:
                if nums[i] != nums[i+1]:
                    number = nums[i]
                    break
            elif (i == length-1):
                if nums[i-1] != nums[i]:
                    number = nums[i]
                    break
            else:
                if (nums[i-1] != nums[i]) and (nums[i] != nums[i+1]):
                    number = nums[i]
                    break
        return number
        