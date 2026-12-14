class Mystack:
    def __init__(self):
        self.stack = []
    
    def get_size(self):
        return len(self.stack)
    
    def is_empty(self):
        return self.get_size() == 0
    
    def display(self):
        if self.is_empty():
            print("Empty Stack")
            return
        for i in self.stack[::-1]:
            print(i)
        print()
        
    def push(self,data):
        self.stack.append(data)
        self.display()
        print(f'Pushed element: {data}')
        return
        
    def pop(self):
        if self.is_empty():
            print("Empty Stack")
            return None
        popped = self.stack.pop()
        self.display()
        print(f'Popped element: {popped}')
        
    def peek(self):
        if self.is_empty():
            print("Empty Stack")
            return None

        print(f'Peeked element: {self.stack[-1]}')
        
        
mystack = Mystack()
mystack.push(20)
mystack.push(30)
mystack.push(40)
mystack.pop()
mystack.peek()
print(mystack.get_size())