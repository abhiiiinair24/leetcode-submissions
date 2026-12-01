class Solution:
    def arrayRankTransform(self, arr: list[int]) -> list[int]:
        
        dict = {}
        heap = []

        distinctarr = set(arr)
        sortedarray = sorted(distinctarr)
        # print(sortedarray)
        # print(arr)

        for index,val in enumerate(sortedarray):
            dict[val] = index+1
        
        ans = []
        for val in arr:
            ans.append(dict[val])
        

        # print(ans)

        return ans
        
