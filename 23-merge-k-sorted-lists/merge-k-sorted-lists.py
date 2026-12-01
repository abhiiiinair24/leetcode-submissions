# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def mergeKLists(self, lists: list[ListNode | None]) -> ListNode | None:

        k = len(lists)

        heap = []

        dummynode = ListNode(0)
        head = dummynode
        for i in range(k):
            if lists[i]:
                heapq.heappush(heap,(lists[i].val,i,lists[i]))

        
        while heap:
            popelement, index, node = heapq.heappop(heap)

            #finalres.append(popelement)
            head.next = node
            head = head.next

            if node.next:
                heapq.heappush(heap,(node.next.val,index,node.next))
        
        return dummynode.next
        
        
        




        