def postorder_traversal(node):
    if not node:
        return None
    
    for child in child.children:
        postorder_traversal(child)
    print(node.val, end = ' ')