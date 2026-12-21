class Solution:
    def isPalindrome(self, s: str) -> bool:
        sList = list(s)
        sNoSpace = []
        alphabet = ["a", "b", "c", "d", "e", "f", "g", "h", "i", "j", "k",
        "l", "m", "n", "o", "p", "q", "r", "s", "t", "u", "v", "w", "x", "y", "z"]
        numeric = ["0", "1", "2", "3", "4", "5", "6", "7", "8", "9"]
        for i in sList:
            if i.lower() in alphabet:
                sNoSpace.append(i.lower())
            
            if i in numeric:
                sNoSpace.append(i)
        
        start = 0
        end = len(s)-1

        while start <= end:
            if not s[start].isalnum():
                start += 1
                continue
            if not s[end].isalnum():
                end -= 1
                continue
            if s[start].lower() != s[end].lower():
                return False
            start +=1
            end-=1
        return True        