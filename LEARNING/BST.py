class TreeNode:
    def __init__(self,val):
        self.val = val
        self.left = None
        self.right = None
        
def inorder(node):
    if not node:
        return
    inorder(node.left)
    print(node.val, end = ' ')
    inorder(node.right )
        
# Insertion in BST

def insert(root,key):
    if not root:
        return TreeNode(key)
    if key < root.val:
        root.left = insert(root.left, key)
    else:
        root.right = insert(root.right, key)
        
    return root 

# Searching in BST

def search(node,key):
    if not node or (node.val == key):     # not node means Node doesn't exist
        return node
    
    if key < node.val:
        return search(node.left, key)
    return search(node.right, key)

# Deletion in BST

def delete(node,key):
    if not node:
        return None
    if key < node.val:
        node.left = delete(node.left)
    elif key > node.val:
        node.right = delete(node.right)
    else:
        # Case 1 and Case 2
        if not node.left:
            return node.right
        if not node.right:
            return node.left
        
        # Case 3
        succ = node.right
        while succ.left:
            succ = succ.left
            
        node.val = succ.val
        node.right = delete(node.right, succ.val)
    
    return node
        
root = TreeNode(40)
root.left = TreeNode(30)
root.right = TreeNode(50)
root.left.left = TreeNode(25)
root.left.right = TreeNode(35)
root.right.left = TreeNode(45)
root.right.right = TreeNode(60)

root = insert(root, 70)
inorder(root)