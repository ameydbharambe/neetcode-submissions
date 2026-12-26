class Solution:
    def plusOne(self, digits: List[int]) -> List[int]:
        numDigits = len(digits)
        lsd = digits[numDigits-1]

        if lsd != 9:
            digits[numDigits-1] += 1
        
        if lsd == 9:
            digits[numDigits-1] = 0
            index = 1
            while digits[numDigits-1-index] == 9:
                digits[numDigits-1-index] = 0
                index += 1
            #Alternate Solution to tracking count: read backwards and if the last digit is not  9           then just add one to the lsd and return (stop) if 9 keep continuing till not 9 and add 1 
            if digits.count(0) != numDigits:
                digits[numDigits-1-index] += 1
            else:
                digits.insert(0, 1)


        
        return digits
        



        