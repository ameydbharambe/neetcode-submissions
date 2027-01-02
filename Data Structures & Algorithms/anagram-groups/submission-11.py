class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        strsLength = len(strs)
        anagrams = {}

        totalAnagrams = []

        #Store a hashmap with arrays of each arrangement
        for i in range(strsLength):
            stringSorted = "".join(sorted(strs[i]))
            if stringSorted not in anagrams:
                anagrams[stringSorted] = []
        

        #Sort each string and group to hashmap where it belongs
        for i in range(strsLength):
            stringSorted = "".join(sorted(strs[i]))
            anagrams[stringSorted].append(strs[i])

        #Add them to the arrays

        for sort in anagrams:
            totalAnagrams.append(anagrams[sort])
        return totalAnagrams




        