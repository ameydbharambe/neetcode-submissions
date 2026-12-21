class Solution:
    def isPalindrome(self, s: str) -> bool:      
        start = 0
        end = len(s)-1

        while start <= end:

            #Move to next relevant character if we cannot check
            if not s[start].isalnum(): #method to check for alphanumeric
                start += 1
                #purpose of continue is to go back in loop so we can check if next char is valid as well
                continue 
            if not s[end].isalnum():
                end -= 1
                continue
            if s[start].lower() != s[end].lower():
                return False
            start +=1
            end-=1
        return True        