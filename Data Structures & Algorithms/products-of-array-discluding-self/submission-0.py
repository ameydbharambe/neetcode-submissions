class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        output = []
        numsLength = len(nums)
        productPrefix = 1
        prefix = [1]
        productSuffix = 1
        suffix = [1]

        for i in range(1, numsLength):
            productPrefix = productPrefix * nums[i-1]  
            prefix.append(productPrefix)

        for j in range(numsLength-1, 0, -1):
            productSuffix = productSuffix * nums[j]
            suffix.append(productSuffix)

        suffix.reverse()

        for k in range(numsLength):
            output.append(prefix[k]*suffix[k])   
        return output

        