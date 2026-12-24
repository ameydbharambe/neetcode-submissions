class Solution:
    def isHappy(self, n: int) -> bool:
        exists = []
        exists.append(n)
        while (exists.count(n) < 2) and (n != 1):
            nStr = str(n)
            sum = 0
            for number in nStr:
                num = int(number)
                sum += num**2
            n = sum
            exists.append(n)
            print(exists)



        if n == 1:
            return True
        else:
            return False
        