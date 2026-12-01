# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def reverseBetween(self, head: Optional[ListNode], left: int, right: int) -> Optional[ListNode]:
        
        dummy = ListNode()
        dummy.next = head
        current = head
        beforeLeft = dummy
        for i in range(left-1):
            print(current.val)
            beforeLeft = current
            current = current.next
        leftNode = current
        current = head
        for i in range(right-1):
            current = current.next
        afterRight = current.next
        rightNode = current

        # reverse the list
        current = leftNode
        prevNode = None
        nextNode = None
        print("reverse the list")
        for i in range(right-left+1):
            nextNode = current.next
            current.next = prevNode
            prevNode = current 
            current = nextNode
        print("end reverse the list")
        # link the reverse list with the big list
        beforeLeft.next = rightNode
        # print("leftNode", leftNode.val)
        # print("afterRight", afterRight.val)
        leftNode.next = afterRight

        return dummy.next
