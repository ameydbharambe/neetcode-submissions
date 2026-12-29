class Solution:

    #Insight: Define blank dictionary outside because we use recursion so memo resets each time so not optimal 

    '''Summary of intuition: Use a dictionary to store previous recursive calls to reuse later so 
    we reduce recursive calls as we don't have to wait till base cases to stop

    '''
    memo = {}
    def climbStairs(self, n: int) -> int:
        count = 0

        #Ensures we start with blank dictionary but each time we call, dictionary does not reset
        array = self.memo


        #Base Case: 0, 1, 2 because rest we can build from them
        if (n == 0) or (n == 1) or (n == 2):
            array[n] = n
            return array[n]
        elif (n in array): #Keep array like cache and store previous recursive call values
            count = array[n]
            return array[n]

        else:

            #Storing number of ways for previous recursive calls reduces number of recurive calls because we can stop earlier
            count = count + self.climbStairs(n-1) + self.climbStairs(n-2)
            array[n] = count
            return array[n]




        