"Implementing Stack using Linked List"

class Node:
    def __init__(self,data):
        self.data = data
        self.next = None
        
class Stackusinglinkedlist:
    def __init__(self):
        self.top = None
        
    def is_empty(self):
        return self.top is None
    
    def display(self):
        if self.is_empty():
            print("Empty Stack... cannot Display")
            return 
        current = self.top
        while current:
            print(current.data)
            current = current.next
        print()
    
    def push(self,data):
        node = Node(data)
        node.next = self.top
        self.top = node
        print(f'Pushed element: {data}')
        self.display()
        
    def pop(self):
        if self.is_empty():
            print("Empty Stack... cannot Pop")
            return None
        
        popped = self.top.data
        self.top  = self.top.next
        print(f'Popped element: {popped}')
        self.display()
    
    def peek(self):
        if self.is_empty():
            print("Empty Stack... cannot Peek")
            return None
        
        print(f'Peek element: {self.top.data}')


mystack = Stackusinglinkedlist()
mystack.display()
mystack.push(10)
mystack.push(20)
mystack.push(30)
mystack.pop()
mystack.display()