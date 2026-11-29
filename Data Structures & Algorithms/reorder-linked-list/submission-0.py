# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:

    """
    Time: O(N)
    Space: O(1)
    """
    def reorderList(self, head: Optional[ListNode]) -> None:
        # Find the middle of list
        slow = fast = head
        while fast and fast.next:
            slow = slow.next
            fast = fast.next.next

        # Split list in the middle mid into L1 and L2
        mid = slow
        l1, l2 = head, mid.next
        mid.next = None
        
        # Reverse L2
        current, last = l2, None
        while current:
            tmp = current.next
            current.next = last
            last = current
            current = tmp
        l2 = last

        # Merge by inserting elements of L2 into L1
        while l2:
            tmp = l1.next
            tmp_2 = l2.next
            l1.next = l2
            l1 = l1.next
            l1.next = tmp
            l1 = l1.next
            l2 = tmp_2

        return
