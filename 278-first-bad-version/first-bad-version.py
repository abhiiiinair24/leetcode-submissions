# The isBadVersion API is already defined for you.
# def isBadVersion(version: int) -> bool:

class Solution:
    def firstBadVersion(self, n: int) -> int:

        if n == 1:
            return 1
        
        low,high = 1,n

        while low <= high:
            mid = (low+high) //2

            bad = isBadVersion(mid)

            if bad:
                high = mid -1

            else:
                low = mid +1
            

            # if self.firstBadVersion(mid) == False:
            #     low = mid +1
            # elif self.firstBadVersion(mid) == True:
            #     high = mid -1
        
        return low