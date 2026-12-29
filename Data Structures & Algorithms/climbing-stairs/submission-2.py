class Solution:

    memo = {}
    def climbStairs(self, n: int) -> int:
        count = 0
        array = self.memo

        if (n == 0) or (n == 1) or (n == 2):
            array[n] = n
            return array[n]
        elif (n in array):
            count = array[n]
            return array[n]

        else:
            count = count + self.climbStairs(n-1) + self.climbStairs(n-2)
            array[n] = count
            return array[n]




        