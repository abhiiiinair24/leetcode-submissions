class Solution:
    def containsDuplicate(self, nums: list[int]) -> bool:
        dict = {}

        for values in nums:
            if values in dict:
                dict[values] += 1
            else:
                dict[values] = 1
        
        print(dict)
        for _,values in dict.items():
            if values > 1:
                return True

        return False
        
        