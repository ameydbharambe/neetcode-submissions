class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        sFreq = {}
        tFreq = {}
        sLen = len(s)
        tLen = len(t)


        if sLen != tLen:
            return False

        for sChar in s:
            sFreq[sChar] = 0
        
        for count in s:
            sFreq[count] += 1
        
        for tChar in t:
            tFreq[tChar] = 0

        for count in t:
            tFreq[count] += 1
        
        tValues = tFreq.keys()
        sValues = sFreq.keys()

        for i in tValues:
            if i not in sValues:
                return False

        for comparison in s:
            if sFreq[comparison] != tFreq[comparison]:
                return False

        return True
        