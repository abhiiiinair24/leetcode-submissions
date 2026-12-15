class Solution:
    def arrangeCoins(self, n: int) -> int:
        
        low,high = 1,n

        while low <= high:
            mid = (low+high) // 2

            print('Mid: ',mid)
            valcheck = mid * (mid+1) //2
            print('Value check: ',valcheck)

            if valcheck == n:
                return mid
            elif valcheck < n:
                low = mid + 1
            else: 
                high = mid -1
        
        return high
            
            

             