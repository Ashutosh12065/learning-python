from collections import deque

def level_order_traversal(node):
    if not node:
        return 
    
    q = deque([node])
    while q:          # As long as the queue is not empty we will do the actions inside while loop
        current = q.popleft()        # This pops the starting value from queue
        print(current.val, end = ' ')
        
        if current.left:              # Check if the current node has any node on the left
            q.append(current.left)
        if current.right:             # Check if the current node has any node on the right
            q.append(current.right)