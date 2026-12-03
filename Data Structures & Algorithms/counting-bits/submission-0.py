class Solution:
    def countBits(self, n: int) -> List[int]:
        output = []

        for i in range(n+1):
            count = 0
            for j in range(32):
                if ((i >> j) & 1) == 1:
                    count += 1
            output.append(count)


        



        return output