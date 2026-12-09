class Solution:
    def topKFrequent(self, nums: list[int], k: int) -> list[int]:
        dict = {}

        for key in nums:
            if key in dict:
                dict[key] += 1
            else:
                dict[key] = 1
        
        print(dict)

        maxheap = []

        for key,value in dict.items():
            if not maxheap:
                heapq.heappush_max(maxheap,(value,key))
            else:
                heapq.heappush_max(maxheap,(value,key))

        print(maxheap)
        res = []

        while k:
            _,popval = heapq.heappop_max(maxheap)
            res.append(popval)
            heapq.heapify_max(maxheap)
            k -=1
        
        return res

        # for value,key in maxheap[:k]:
        #     popval = heapq.heapop_max(maxheap)
        #     res.append(key)
        #     #print(res)
        # return res

