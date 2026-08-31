from typing import Optional
class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next

class Solutions:
    def addTwoNumbers(self,l1:Optional[ListNode],l2:Optional[ListNode])->Optional[ListNode]:
        dummyHead = ListNode(0)
        current = dummyHead
        carry = 0
        while l1 or l2 or carry !=0:
            if l1 !=None:
                digit1 = l1.val
                l1=l1.next
            else:
                digit1 = 0
            if l2 !=None:
                digit2 = l2.val
                l2 = l2.next
            else: 
                digit2 = 0
            total = digit1+digit2+carry
            print(digit1, digit2, carry, total)
            carry = total//10
            current.next = ListNode(total%10)
            current = current.next
        
        return dummyHead.next


l1 =ListNode(2,ListNode(4,ListNode(3)))
l2 = ListNode(5,ListNode(6,ListNode(4)))
result = Solutions().addTwoNumbers(l1,l2)


current = result

while current:
    print(current.val, end=" → ")
    current = current.next

print("None")