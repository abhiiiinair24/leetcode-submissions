class Solution:
    def isNStraightHand(self, hand: list[int], groupSize: int) -> bool:

        if len(hand) % groupSize != 0:
            return False
        
        counts = {}
        for value in hand:
            if value in counts:
                counts[value] +=1 
            else:
                counts[value] = 1
        
        sortedCounts = sorted(counts)
        print(sortedCounts)
        heap =[]

        for values in sortedCounts:
            heapq.heappush(heap,values)

        # for values in counts.values():
        #      heapq.heappush_max(heap,values)
        
        print('Heap: ',heap)
        
        while heap:

            start = heap[0]
            for card in range(start,start+groupSize):
                if counts.get(card,0) == 0:
                    return False
                counts[card] -=1
            
            while heap and counts[heap[0]] == 0:
                heapq.heappop(heap)

        return True
            # temp = []
            # for i in range(1,groupSize+1):               
            #     if heap:
            #         freq = heapq.heappop(heap)
            #         print('Popped: ',freq,' and value of i: ',i)  
            #         counts[freq] -=1
            #         if counts.get(freq+1, 0) == 0:
            #             return False
            #         else:
            #             if counts[freq] > 0:
            #                 temp.append(freq) 
            #         print('Temp: ',temp)
            
            # for values in temp:
            #      heapq.heappush(heap,values)
            # heapq.heapify(heap)
        # print('Heap now: ', heap)
        # if not heap:
        #     return True 
        # return False       


        