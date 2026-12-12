class Solution:
    def mySqrt(self, x: int) -> int:
        
        if x < 2:
            return x
        
        low , high = 0,x

        while low <= high:
            mid = (low+high) // 2

            square = mid * mid
            if square == x:
                return mid
            elif square > x:
                high = mid-1
            elif square < x:
                low = mid+1
        
        return high