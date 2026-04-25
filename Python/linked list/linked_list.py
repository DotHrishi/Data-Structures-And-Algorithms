class Node:
    def __init__(self,data):
        self.data=data
        self.next=None

class LinkedList:
    def __init__(self):
        self.head=None

    def append(self,data):
        newNode=Node(data)
        if self.head is None:
            self.head=newNode
            return
        
        lastNode=self.head
        while lastNode.next:
            lastNode=lastNode.next
        lastNode.next=newNode

    def printList(self):
        currNode=self.head
        while currNode:
            print(currNode.data)
            currNode=currNode.next

    def prepend(self,data):
        newNode=Node(data)
        newNode.next=self.head
        self.head=newNode
    
    def insertAfterNode(self,prevNode,data):
        if not prevNode:
            print("Previous node does not exist")
            return
        newNode=Node(data)
        newNode.next=prevNode.next
        prevNode.next=newNode

    def deleteNode(self,key):
        currNode=self.head
        if currNode and currNode.data==key:
            self.head=currNode.next
            currNode=None
            return
        
        prev=None
        while currNode and currNode.data!=key:
            prev=currNode
            currNode=currNode.next

        if currNode is None:
            return
    
        prev.next=currNode.next
        currNode=None

    def delete_node_at_pos(self, pos):
        if self.head:
            cur_node=self.head
            if pos==0:
                self.head=cur_node.next
                cur_node=None
                return
            
            prev=None
            count=0
            while cur_node and count!=pos:
                prev=cur_node
                cur_node=cur_node.next
                count+=1
            
            if cur_node is None:
                return
            
            prev.next=cur_node.next
            cur_node=None

    def len_iterative(self):
        count=0
        cur_node=self.head
        while cur_node:
            count+=1
            cur_node=cur_node.next
        return count
    
    def reverse(self):
        
    
llist = LinkedList()
llist.append("A")
llist.append("B")
llist.append("C")
llist.prepend("E")
llist.append("D")
llist.deleteNode("C")
llist.deleteNode("E")

llist.printList()