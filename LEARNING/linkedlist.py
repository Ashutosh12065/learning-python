class Node:
    
    def __init__(self,data):
         self.data = data
         self.next = None
         ''' In this (data) is the value stored in a node and next is the variable storing the (address of the next node) '''
        
class SinglyLinkedList:
    
    def __init__(self):
        self.head = None
        
    def get_length(self):
        ''' This is used to get the length of a singly linked list '''
        length = 0
        current = self.head
        while current:
            length = length + 1
            current = current.next
        return length
    
    def display(self):
        ''' This is used to display the linked list '''
        if not self.head:
            return ("Empty List")
        else:
            current = self.head
            while current:
                print(current.data , end = ' ')   
                current = current.next
            print()
            
    def insert_at_beginning(self,value):
        node = Node(value)
        if self.head:        # This is the condition to assign the head to the new node when the head already connected to a node
            node.next = self.head
        self.head = node   # This is the condition when there is no node connected to the head so it is assigning head to the new node
        self.display()
    
    def insert_at_end(self,value):
        node = Node(value)
        if self.head:
            current = self.head
            while current.next:
                current = current.next
            current.next = node
        else:
            self.head = node
        self.display()
        
    def insert_in_middle(self,pos,value):
        n = self.get_length()
        if (pos < 0) or (pos > n):
            print("Invalid Position")
        elif pos == 0:
            self.insert_at_beginning(value)
        elif pos == n:
            self.insert_at_end(value)
        else:
            node = Node(value)
            p = self.head
            q = None
            for i in range(pos):
                q = p
                p = p.next
            q.next = node
            node.next = p         
        self.display()
            
    def search(self,key):
        if not self.head:
            print("List is empty")
        else:
            pos=0     # This is a variable which is used as index 
            current = self.head
            while current:
                if current.data == key:
                    print(f'{key} found at position {pos}')
                    return
                pos += 1
                current = current.next
            print(f'{key} not found in list')
    
    def deletion_at_beginning(self):
        if self.head:
            current = self.head
            self.head = current.next
            current.next = None
            self.display()
        else:
            print("Cannot delete from empty list")
        self.display()
            
    def deletion_at_end(self,p,q):
        if self.head:
            self.head = p
            q = None
            while p.next:
                q = p
                p = p.next
            if p == self.head:
                self.head = None   # This condition is for when list has only 1 element
            else:
                q.next = None    # This condition is for list with more than 1 element
        else:
            print("List is empty")
        self.display()
            
    def deletion_in_middle(self,n,pos):
        n = self.get_length()
        if (pos<0) or (pos>=n):
            print("IndexError - Invalid Index")
        elif pos == 0:
            self.deletion_at_beginning()
        elif pos == n-1:
            self.deletion_at_end()
        else:
            q = None
            p = self.head
            for i in range(pos):
                q = p
                p = p.next
            q.next = p.next
            p.next = None
            self.display()
            
a = SinglyLinkedList()
