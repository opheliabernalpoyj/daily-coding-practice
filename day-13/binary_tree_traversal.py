"""Day 13: binary tree inorder traversal."""


class TreeNode:
    def __init__(self, value, left=None, right=None):
        self.value = value
        self.left = left
        self.right = right


def inorder_traversal(root):
    """Return values from an inorder (left, root, right) traversal."""
    result = []
    stack = []
    current = root
    while current is not None or stack:
        while current is not None:
            stack.append(current)
            current = current.left
        current = stack.pop()
        result.append(current.value)
        current = current.right
    return result


if __name__ == "__main__":
    tree = TreeNode(4, TreeNode(2, TreeNode(1), TreeNode(3)), TreeNode(6, TreeNode(5), TreeNode(7)))
    assert inorder_traversal(tree) == [1, 2, 3, 4, 5, 6, 7]
    assert inorder_traversal(None) == []
    assert inorder_traversal(TreeNode(10)) == [10]
    assert inorder_traversal(TreeNode(2, TreeNode(1))) == [1, 2]
    print(inorder_traversal(tree))
    print("All tests passed.")
