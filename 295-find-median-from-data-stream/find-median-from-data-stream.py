class MedianFinder:

    def __init__(self):
        self.array = []
        self.lowerheap = []
        self.upperheap = []

    def addNum(self, num: int) -> None:

        if not self.lowerheap:
            heapq.heappush_max(self.lowerheap,num)
           # print('Happens only oncee')
        
        elif num <= self.lowerheap[0]:
            heapq.heappush_max(self.lowerheap,num)
        else:
            heapq.heappush(self.upperheap,num)

        n1 = len(self.lowerheap)
        n2 = len(self.upperheap)

        if (n1 - n2) >1 :
            popval = heapq.heappop_max(self.lowerheap)
            heapq.heappush(self.upperheap,popval)
        elif n2 - n1 > 1:
            popval = heapq.heappop(self.upperheap)
            heapq.heappush_max(self.lowerheap,popval)



        # self.array.append(num)
        # #print(self.array)
        # self.array = sorted(self.array)

    def findMedian(self) -> float:
        
        n = len(self.lowerheap) + len(self.upperheap)

        if n % 2 == 0:
            #print ('Length : ', n)
            return ((self.lowerheap[0] + self.upperheap[0]) / 2)
        else:
            
            if len(self.lowerheap) > len(self.upperheap):
                print('Inside this: ',self.lowerheap[0])
                return self.lowerheap[0]
            else:
                return self.upperheap[0]
        


        # n = len(self.array)
        # #print('Length: ',n)

        # if n % 2 == 0:
        #     s1 = n //2
        #     #print('Sum1: ',s1)
        #     s2 = s1 + 1
        #     #print('Sum2: ',s2)
        #     sums = self.array[s1-1] + self.array[s2-1]
        #     val = sums/2
        #     return val
        # else:
        #     #print('Value of odd: ',self.array[n//2])
        #     return self.array[n//2]
        


# Your MedianFinder object will be instantiated and called as such:
# obj = MedianFinder()
# obj.addNum(num)
# param_2 = obj.findMedian()