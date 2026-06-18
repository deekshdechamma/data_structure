class Node:
    def __init__(self, data):
        self.data = data
        self.left = None
        self.right = None
    def insert(root, data):
        if root is None:
            return Node(data)
        if data < root.data:
            root.left = insert(root.left, data)
        else:
            root.right = insert(root.right, data)
        return root
    def print_tree(root):
        if root:
            print_tree(root.left)
            print(root.data, end=" ")
            print_tree(root.right)
root = None
root = insert(root, 10)
root = insert(root, 5)
root = insert(root, 20)
root = insert(root, 3)
root = insert(root, 7)

print("Tree elements:")
print tree(root)


    
