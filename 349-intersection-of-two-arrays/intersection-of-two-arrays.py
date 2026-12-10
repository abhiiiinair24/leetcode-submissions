class Solution:
    def intersection(self, nums1: list[int], nums2: list[int]) -> list[int]:


        dict = {}
        for num in nums1:
            if num in dict:
                dict[num] += 1
            else:
                dict[num] = 1
        
        print(dict)

        res = set()
        for key,val in dict.items():
            if key in nums2:
                res.add(key)
        
        return list(res)



        