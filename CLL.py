class Node:
    
    def __init__(self,val):
        self.data = val
        self.next = None
    
class CircularLinkedList:
    
    def __init__(self):
        self.head = None
        self.length = 0    # We have taken this variable because we will update the length of the linked list in real time this is because we cannot use the length function again and again for a very large data set
    
    def is_empty(self):
        return self.head is None
        
    def display(self):
        if self.is_empty():
            print('Empty')
        else:
            current = self.head
            while True:
                print(current.data , end=" ")
                current = current.next
                if current == self.head:
                    break
            print()
            
    def insertion_at_beginning(self,val):
        node = Node(val)
        if self.is_empty():
            self.head = node      # This is the insertion of a node when the CLL is empty
            node.next = self.head
        else:
            current = self.head
            while current.next != self.head:  # Iterating the CLL 
                 current = current.next 
            current.next = node
            node.next = self.head
            self.head = node
        self.length += 1  # This is done to increase the size of the CLL in real time
        self.display()
        
    def insertion_at_end(self,val):
        node = Node(val)
        if self.is_empty(self):
            self.head = node
            node.next = self.head
        else:
            current = self.head
            while current.next != self.head:
                current = current.next
            current.next = node
            node.next = self.head
        self.length += 1
        self.display()
        
    def insertion_in_middle(self,pos,val):
        n = self.length
        node = Node(val)
        if (pos<0) or (pos>0):
            print("IndexError - Invalid Index")
        elif pos == 0:
            self.insertion_at_beginning()
        elif pos == n:
            self.insertion_at_end()
        else:
            current = self.head
            for i in range(pos-1):
                current = current.next  # This will iterate till it reaches the position 
            node.next = current.next      # This will insert the node
            current.next = node
        self.length += 1
        self.display()
        