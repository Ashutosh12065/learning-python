def preorder_traversal(node):
    if not node:
        return None
    
    print(node.val, end = ' ')
    for child in node.children:
        preorder_traversal(child)