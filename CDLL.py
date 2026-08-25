class Node:
    
    def __init__(self,data):
        self.data = data
        self.next = None
        self.prev = None
        
class CircularDoublyLinkedList():
    
    def __init__(self):
        self.head = None
        self.tail = None
        self.length = 0
        
    def is_empty(self):
        return self.head is None
    
    def display_forward(self):
        if self.is_empty():
            print("Empty List")
            return 
            
        current = self.head
        while True:
            print(current.data , end = ' ')
            current = current.next
            if current == self.head:
                break
        print()
        
    def display_backward(self):
        if self.is_empty():
            print("Empty List")
            return

        current = self.tail
        while True:
            print(current.data , end = ' ')
            current = current.prev
            if current == self.tail:
                break
        print()
        
    def insertion_at_beginning(self,,data):
        node = Node(data)
        if self.is_empty():
            self.head = self.tail = node
            node.next = node.prev = node
        else:
            node.next = self.head
            node.prev = self.tail
            self.head.prev = node
            self.tail.next = node
            self.head = node
        self.length += 1
        self.display_forward()
        
    def insertion_at_end(self,data):
        node = Node(data)
        if self.is_empty():
            self.head = self.tail = node
            node.next = node.prev = node
        else:
            node.next = self.head
            node.prev = self.tail
            self.head.prev = node
            self.tail.next = node
            self.tail = node
        self.length += 1
        self.display_forward()
        
    def insertion_in_middle(self,pos,data):
        node = Node(data)
        pos = 0
        n = self.length
        if self.is_empty():
            self.head = self.tail = node
            node.next = node.prev = node
        
        if (pos<0) or (pos>n):
            print("Invalid Position")
            return
        elif pos == 0:
            self.insertion_at_beginning(data)
        elif pos == n:
            self.insertion_at_end(data)
        else:
            # Insrtion logic
            p = self.head
            for i in range(pos):
                p = p.next
            q = p.prev
            
            q.next = node
            node.prev = q
            node.next = p 
            p.prev = node
            
        self.length += 1
        self.display_forward() 
        
    def search(self,key):
        if self.is_empty():
            print("Empty List")
            return
        
        current = self.head
        pos = 0
        while True:
            if current.data == key:
                print(f'{key} found at position {pos}')
                return 
            current = current.next
            pos += 1
            if current == self.head:
                print(f'{key} not found in the list')
                break
            
    def deletion_at_beginning(self):
        if self.is_empty():
            print("Empty List")
            return
        
        if self.length == 1:
            self.head = None
            self.tail = None
        else:
            self.head = self.head.next
            self.head.prev = self.tail
            self.tail.next = self.head
        
        self.length -= 1
        self.display_forward()
        
    def deletion_at_end(self):
        if self.is_empty():
            print("Empty List")
            return
        
        if self.length == 1:
            self.head = self.tail = None
        else:
            self.tail = self.tail.prev
            self.head.prev = self.tail
            self.tail.next = self.head
        
        self.length -= 1
        self.display_forwar()
        
    def deletion_in_middle(self,pos):
        if self.is_empty():
            print("Empty List")
            return
        
        n = self.length 
        if (pos<0) or (pos>=n):
            print("Invalid Position")
            return
        elif pos == 1:
            self.deletion_at_beginning()
        elif pos == n - 1:
            self.deletion_at_end()
        else:
            # Positioning logic
            p = self.head
            for i in range(pos):
                p = p.next
            q = p.prev
            
            # Deletion logic
            q.next = p.next
            p.next.prev = q
            p.next = None
            p.prev = None
            
        self.length -= 1
        self.display_forward()