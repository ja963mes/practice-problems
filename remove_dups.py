class ListNode(object):
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next

class Solution(object):
    def deleteDuplicates(self, head):
        """
        :type head: Optional[ListNode]
        :rtype: Optional[ListNode]
        """
        if head == None:
            return head
        #setting current and prev to head
        current = head
        prev = head
        #iterating through then link list
        while(current.next != None):
            #moving current to the next element
            current = current.next
            #if current.val is equal to the previous value its a repeat
            if(prev.val == current.val):
                #have previous point to the next node current points to
                prev.next = current.next
            else:
                #else move previous forward
                prev = current
        return head

