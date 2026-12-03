# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def rotateRight(self, head: ListNode | None, k: int) -> ListNode | None:
        if not head or not head.next:
            #one node or no node, return as is
            return head
        
        #starting from head, count to get n, once we get n get k mod n to get the 
        #actual turns needed since k>n implies rotating back to start
        #make it a circle, move to kmodn steps then make next head, current tail
        n = 1
        tail = head

        while tail.next:
            tail = tail.next
            n += 1
        
        steps = k % n
        if steps == 0:
            return head #no rotation case
        

        #make it a circle
        tail.next = head

        #move n-steps steps to get ro break off point
        tail_2 = tail
        for i in range(n - steps):
            tail_2 = tail_2.next
        
        #break off
        head_2 = tail_2.next
        tail_2.next = None

        return head_2
