def preorder_traversal(node):
    if not node:         # Confirms if the node exists or not
        return 
    
    print(node.val , end = " ")
    preorder_traversal(node.left)
    preorder_traversal(node.right)