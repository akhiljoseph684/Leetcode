# Definition for singly-linked list.
# class ListNode(object):
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution(object):
    def removeNodes(self, head):
        """
        :type head: Optional[ListNode]
        :rtype: Optional[ListNode]
        """
        current = head
        prev = None
        while current:
            next_node = current.next
            current.next = prev
            prev = current
            current = next_node
        current = prev
        max_value = current.val
        while current and current.next:
            if current.next.val < max_value:
                current.next = current.next.next
            else:
                current = current.next
                max_value = current.val
        p = None
        current = prev
        while current:
            next_node = current.next
            current.next = p
            p = current
            current = next_node
        return p