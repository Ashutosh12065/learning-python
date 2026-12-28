class Node:
    def __init__(self,val):
        self.val = val
        self.children = []
        
root = Node(10)

# Level 1
node_20 = Node(20)
node_30 = Node(30)
node_40 = Node(40)

root.children = [node_20, node_30, node_40]

# Level 2
node_20.children = [Node(50), Node(60), Node(70)]
node_30.children = [Node(80)]
node_40.children = [Node(90), Node(100)]
