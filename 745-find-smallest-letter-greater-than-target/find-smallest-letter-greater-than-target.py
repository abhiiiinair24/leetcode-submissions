class Solution:
    def nextGreatestLetter(self, letters: list[str], target: str) -> str:
        

        #dict = {}
        low = 0
        high = len(letters)-1
        n = len(letters)
        #print(low,high)

        while low <= high:
            mid = (low+high) //2
            #print(mid)

            current = letters[mid]
            print('Mid: ',mid,'Current: ',current)

            if target >= current:
                low = mid +1
                print('Low: ',low,'Target: ',target,'Current: ',current,'High : ',high)
            elif target < current:
                high = mid-1

        print('Outside low value: ',low)  
        if low > high and low < n:
            return letters[low]
        else:
            return letters[0]
            #return letters[low]
