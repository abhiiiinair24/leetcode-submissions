class Solution:
    def isAnagram(self, s: str, t: str) -> bool:

        sdict = {}
        tdict = {}

        for string in s:
            if string in sdict:
                sdict[string] +=1
            else:
                sdict[string] = 1
        
        for string in t:
            if string in tdict:
                tdict[string] +=1
            else:
                tdict[string] = 1
        
        if sdict == tdict:
            return True
        
        return False
        