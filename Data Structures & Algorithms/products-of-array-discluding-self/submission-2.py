class Solution:
    '''
    Intuition of why the prefix * suffix method works: The prefix product at index i where i is in 
    [1, len(nums)] so it contains the product of i-1 integers from the left. While suffix product at same index is product of i-1 integers from the right side. So from both sides we ignore the
    number at index i so it is product of everything else except at index i each time.

    Example: [1, 2, 4, 6]. At index 2, the prefix product would be 1 as only index 1 is counted.
    The suffix product would be 4*6 = 24 as we count the i-1 integers from right's product which 
    is from 4 and 6 so 4*6=24. So the value at index 2 is not included from both sides if we
    multiply them but counts everything else 

    '''
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        output = []
        numsLength = len(nums)
        productPrefix = 1
        prefix = [1]
        productSuffix = 1
        suffix = [1]

        #Prefix Product: Calculate the product of everything except current value from left to right
        '''Simple Terms: array = [1, 2, 4, 6] => Prefix Product = [1, 1, 2, 8] so in other words, 
        #product is one element behind the current value. So if you are on the 2nd element, product
        #is up to 1st element only'''
        for i in range(1, numsLength):
            productPrefix = productPrefix * nums[i-1]  
            prefix.append(productPrefix)

        '''Suffix Product: Calculate the product of everything except current value from right to left (Keep in mind the suffix product is backwards as we are reading right to left but we store the product left to right in code below so we need to reverse)'''
        ''' Simple Terms: array = [1, 2, 4, 6] => Suffix Product: [48, 24, 6, 1]. Our code adds the updated product to right when it should be to left due to reading opposite direction which is why we reverse it. Like prefix product we are one behind so when we reading 2nd item from right, we multiple first item from right'''

        for j in range(numsLength-1, 0, -1):
            productSuffix = productSuffix * nums[j]
            suffix.append(productSuffix)
        suffix.reverse()

        #Multiplying prefix times suffix gives the expected output
        for k in range(numsLength):
            output.append(prefix[k]*suffix[k])   
        return output

        