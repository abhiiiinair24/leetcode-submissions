class Solution:
    def wordPattern(self, pattern: str, s: str) -> bool:

        patternList = list(pattern)
        print(patternList) 
        wordList = []

        for word in s.split():
            wordList.append(word)

        print(wordList)
        n1 = len(patternList)
        n2 = len(wordList)
        if n1 != n2:
            return False
            
        count = {}

        for index,letters in enumerate(patternList):
            if letters in count and count[letters] != wordList[index]:
                return False
            if letters not in count and wordList[index] in count.values():
                return False
            count[letters] = wordList[index]
        
        return True