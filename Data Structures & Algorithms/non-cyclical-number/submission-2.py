class Solution:
    def isHappy(self, n: int) -> bool:
        exists = {}
        exists[n] = 1

        #Use a hashmap/dictionary to store frequency rather than counting in array
        #Key Insight: Use hashmap when needing to store frequency of something
        while (exists[n] < 2) and (n != 1):
            #Alt solution: Use Modular arithmetic and divide by 10 to get each digit and square
            nStr = str(n)
            sum = 0
            for number in nStr:
                num = int(number)
                sum += num**2
            n = sum
            if n not in exists.keys():
                exists[n] = 1
            else:
                exists[n] += 1
            print(exists)



        if n == 1:
            return True
        else:
            return False
        