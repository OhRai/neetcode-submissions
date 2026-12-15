# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def reorderList(self, head: Optional[ListNode]) -> None:
        # 1. split into 2 lists
        slow = fast = head
        while fast and fast.next:
            slow = slow.next
            fast = fast.next.next
        
        # 0, 1, 2, 3 (slow)
        # 4, 5, 6 (fast)

        # 2. reverse the 2nd half
        prev = None
        curr = slow.next
        slow.next = None
        while curr:
            nxt = curr.next
            curr.next = prev
            
            prev = curr
            curr = nxt
        
        # now we have head = 0, 1, 2, 3
        # prev = 6, 5, 4

        # 3. just merge the two lists
        curr1 = head
        curr2 = prev

        res = node = ListNode()
        while curr1 and curr2:
            tmp1, tmp2 = curr1.next, curr2.next
            curr1.next = curr2
            curr2.next = tmp1

            curr1 = tmp1
            curr2 = tmp2
        
        node = curr1 if (curr1 and not curr2) else curr2

        return res.next
