class Solution:
    def isHappy(self, n: int) -> bool:
        if n == 1:
            return True
        
        seennumber = set()
        #seennumber.add(n)
        #print(seennumber)
        sumval = sum(int(digit)**2 for digit in str(n))

        while n != 1:
            if n in seennumber:
                return False

            seennumber.add(n)
            n = sum(int(digit)**2 for digit in str(n))


        return True



        

        