class Solution:
    def isValid(self, s: str) -> bool:
        validStack = []
        sLen = len(s)
        count = 0
        count1 = 0

        #Edge Case 1: Only one parentheses so index out of range and no pair
        if sLen == 1:
            return False

        '''General Logic: Loop through string and store opening parentheses in stack. If we meet a  closing parentheses then check if matches the opening parentheses in front of stack. 
        If yes, then move on and pop current open parentheses from stack to check next parentheses
        Else, it is not matching and we output False. 
        '''
        for i in range(sLen):
            if (s[i] == "(") or (s[i] == '{') or (s[i] == "["):
                validStack.append(s[i])
                count1 += 1

            #Edge Case 2: No opening parentheses only closing so invalid
            if len(validStack) == 0:
                return False
            if (s[i] == ")"):
                if validStack[-1] != "(":
                    return False
                validStack.pop()
                count += 1

            if (s[i] == "}"):
                if validStack[-1] != "{":
                    return False
                validStack.pop()
                count += 1
            if (s[i] == "]"):
                if validStack[-1] != "[":
                    return False
                validStack.pop()
                count += 1

        print(count1)
        print(count)

        #Edge Case 3: There are no closing parentheses (stack is not emptied)
        #Edge Case 4: Not all parentheses are closed
        #Solution: Keep track of number of open and close parentheses and check if equal
        if (count == 0 ) or (count1 != count):
            return False

        return True 

        