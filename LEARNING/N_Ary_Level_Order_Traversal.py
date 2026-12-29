from collections import deque
def level_order_traversal(node):
    if not node:
        return None
    
    q = deque([node])
    while q:
        curr = q.popleft()
        print(curr.val, end = ' ')
        for child in curr.children:
            q.append(child)
            