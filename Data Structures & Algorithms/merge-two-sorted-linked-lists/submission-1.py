# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def mergeTwoLists(self, list1: Optional[ListNode], list2: Optional[ListNode]) -> Optional[ListNode]:
        # if list1 is None:
        #     return list2
        # if list2 is None:
        #     return list1
        dummy = node = ListNode()
        i1=list1
        i2=list2
        while i1 and i2:
            if i1.val < i2.val:
                node.next = i1
                i1=i1.next
            else:
                node.next = i2
                i2=i2.next
            node=node.next

        node.next = i1 or i2
        return dummy.next
        