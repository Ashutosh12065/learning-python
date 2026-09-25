''' Implementation of Queues ''' 

" Using List - "

class QueueUsingList:
    def __init__(self):
        self.queue = []
        
    def is_empty(self):
        return len(self.queue) == 0
    
    def display(self):
        if self.is_empty() == True:
            print("Queue is Empty")
            return 
        print(self.queue)
    
    def enqueue(self,data):
        self.queue.append(data)
        self.display()
    
    def dequeue(self):
        if self.is_empty() == True:
            print("Queue is Empty")
            return 
        dequeued = self.queue.pop(0)               # In list pop can take index as argument so pop is used to remove the first elemment 
        self.display()
        return dequeued

    def front_peek(self):
        if self.is_empty() == True:
            print("Queue is Empty")
            return
        return self.queue[0]
    
    def rear_peek(self):
        if self.is_empty() == True:
            print("Queue is Empty")
            return
        return self.queue[-1]
    
muqueue = QueueUsingList()
muqueue.display()
muqueue.enqueue(10)
muqueue.enqueue(20)
muqueue.enqueue(30)
muqueue.enqueue(40)
muqueue.dequeue()





'------------------------------------------------------------------------------------------------------------------------------------------'





" Using Linked List - "

class Node:
        def __init__(self,data):            
            self.data = data
            self.next = None
            
class QueueUsingLinkedList:
    def __init__(self):
        self.rear = self.front = None
        
    def is_empty(self):
        return self.front or self.rear is None
    
    def display(self):
        if self.is_empty() == True:
            print("Cannot Display... Queue is Empty")
            return 
        current = self.front
        while current:
            print(current.data , end = " ")
            current = current.next
        print()
        
    def enqueue(self,node):
        node = Node.data
        if self.is_empty() == True:
            self.front = self.rear = node
        else:
            self.rear.next = node
            self.rear = node
        self.display()
    
    def dequeue(self):
        if self.is_empty() == True:
            print("Cannot Dequeue... Queue Empty")
            return 
        current = self.front            # Take a refernece pointer
        self.front = current.next                # Move the front to next node 
        if not self.front:              # This condition is to check for single element if there is single element (front becomes none) then the rear also becomes none  
            self.rear = None
        dequeued = current.data
        self.display()
        return dequeued
    
    def front_peek(self):
        if self.is_empty() == True:
            print("Queue is Empty")
            return
        return self.front.data
    
    def rear_peek(self):
        if self.is_empty() == True:
            print("Queue is Empty")
            return
        return self.rear.data
    
    
    
    
'-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------'  
    
    
    

" Using Collections - "

from collections import deque

class QueueUsingCollections:
    def __init__(self):
        self.queue = deque()
        
    def is_empty(self):
        return len(self.queue) == 0
    
    def display(self):
        if self.is_empty() == True:
            print("Cannot display... Queue is Empty")
        else:
            print(self.queue)
            
    def enqueue(self,data):
        self.queue.append(data)
        self.display()
        
    def dequeue(self):
        if self.is_empty() == True:
            print("Cannot dequeue... Queue is Empty")
            return
        dequeued = self.queue.popleft()                # Deque uses popleft/popright instead of pop 
        self.display()
        return dequeued
    
    def front_peek(self):
        if self.is_empty() == True:
            print("Cannot front peek... Queue is Empty")
            return
        return self.queue[0]
    
    def rear_peek(self):
        if self.is_empty == True:
            print("Cannot rear peek... Queue is Empty")
            return 
        return self.queue[-1]