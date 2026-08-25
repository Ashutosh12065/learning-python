class Node:
    
    def __init__(self,data):
        self.data = data
        self.prev = None
        self.next = None
        
class DoublyLinkedList:
    
    def __init__(self):
        self.head = None
        self.tail = None
        self.length = 0
        
    def is_empty(self):
        return self.head is None
    
    def display_forward(self):
        if self.is_empty():
            print("Empty List")
        else:
            current = self.head
            while current:
                print(current.data , end = " <--> " if current.next else "\n")
                current = current.next 
                
    def display_backward(self):
        if self.is_empty():
            print("Empty List")
        else:
            current = self.tail
            while current:
                print(current.data , end = " <--> " if current.prev else "\n")
                current = current.prev
                
    def insertion_at_beginning(self,data):
        node = Node(data)
        if self.is_empty():
            self.head = node
            self.tail = node
        else:
            node.next = self.head
            self.head.prev = node
            self.head = node
        self.length += 1
        self.display_forward()
        
    def insertion_at_end(self,data):
        node = Node(data)
        if self.is_empty():
            self.head = node
            self.tail = node
        else:
            self.tail.next = node
            node.prev = self.tail
            self.tail = node
        self.length += 1
        self.display_forward()
    
    def insert_at_middle(self,pos,data):
        if (pos<0) or (pos>self.length):
            print("Invalid Position")
            return 
        elif pos == 0:
            self.insertion_at_beginning(data)
        elif pos == self.length:
            self.insertion_at_end(data)
        else:
            # new node
            node = Node(data) 
            # positioning pointers p and q
            p = self.head
            for i in range(pos):
                p = p.next
            q = p.prev
            # insertion logic
            q.next = node
            node.prev = q
            node.next = p
            p.prev = node
        self.length += 1
        self.display_forward()
        
    def search(self,key):
        if self.is_empty():
            print("List is empty")
            return
        pos = 0
        current = self.head
        while current:
            if current.data == key:
                print(f'{key} found at position {pos}')
                return 
            current = current.next
            pos += 1
        print(f'{key} not found in the list')
        
    def deletion_at_beginning(self):
        if self.is_empty():
            print("List is empty")
            return
        if self.length == 1:
            self.head = None
            self.tail = None
        else:
            current = self.head
            self.head = self.head.next
            self.head.prev = None
            current.next = None
        self.length -= 1
        self.display_forward()
        
    def deletion_at_end(self):
        if self.is_empty():
            print("List is empty")
            return
        if self.length == 1:
            self.head = None
            self.tail = None
        else:
            current = self.tail
            self.tail = self.tail.prev
            self.tail.next = None
            current.prev = None
        self.length -= 1
        self.display_forward()
        
    def deletion_in_middle(self,pos):
        if self.is_empty():
            print("List is empty")
            return
        if (pos>0) or (pos<self.length):
            print("Invalid Position")
            return
        elif pos == 0:
            self.deletion_at_beginning()
        elif pos == self.length - 1:
            self.deletion_at_end()
        else:
            # positioning the pointers
            p = self.head
            for i in range(pos):
                p = p.next
            q = p.prev
            # deletion logic
            q.next = p.next
            p.next.prev = q
            p.next = None
            p.prev = None
        self.length -= 1
        self.display_forward()