class Solution:
    def isHappy(self, n: int) -> bool:
        exists = {}
        exists[n] = 1
        while (exists[n] < 2) and (n != 1):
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
        