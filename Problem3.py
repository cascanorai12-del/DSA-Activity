class Node:
    def __init__(self, data):
        self.data = data
        self.left = None
        self.right = None


class BinarySearchTree:
    def __init__(self):
        self.root = None

    def insert(self, data):
        self.root = self._insert(self.root, data)

    def _insert(self, root, data):
        if root is None:
            return Node(data)

        if data < root.data:
            root.left = self._insert(root.left, data)
        elif data > root.data:
            root.right = self._insert(root.right, data)

        return root

    def search(self, data):
        return self._search(self.root, data)

    def _search(self, root, data):
        if root is None or root.data == data:
            return root

        if data < root.data:
            return self._search(root.left, data)

        return self._search(root.right, data)

    def inorder(self):
        self._inorder(self.root)

    def _inorder(self, root):
        if root:
            self._inorder(root.left)
            print(root.data, end=" ")
            self._inorder(root.right)


# Create BST
bst = BinarySearchTree()

values = [50, 30, 70, 20, 40, 60, 80]

for value in values:
    bst.insert(value)

print("BST Inorder Traversal:")
bst.inorder()

print("\n")

# Search for a value
number = 40

if bst.search(number):
    print(number, "was found in the BST.")
else:
    print(number, "was not found in the BST.")