class Solution:
    def isValid(self, s: str) -> bool:
        validStack = []
        sLen = len(s)
        count = 0
        count1 = 0
        if sLen == 1:
            return False

        for i in range(sLen):
            if (s[i] == "(") or (s[i] == '{') or (s[i] == "["):
                validStack.append(s[i])
                count1 += 1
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
        if (count == 0 ) or (count1 != count):
            return False

        return True 

        