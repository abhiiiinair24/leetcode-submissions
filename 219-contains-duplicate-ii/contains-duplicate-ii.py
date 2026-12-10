class Solution:
    def containsNearbyDuplicate(self, nums: list[int], k: int) -> bool:

        dict = {}

        for i,num in enumerate(nums):
            if num in dict:
                j = dict.get(num, 0)
                val = abs(i-j)
                if val <= k:
                    return True
            dict[num] = i
        
        return False
        #print(dict)
        