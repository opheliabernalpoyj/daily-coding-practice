"""Day 12: reverse a singly linked list iteratively."""


class Node:
    def __init__(self, value, next_node=None):
        self.value = value
        self.next = next_node


def from_list(values):
    head = None
    for value in reversed(values):
        head = Node(value, head)
    return head


def to_list(head):
    values = []
    while head is not None:
        values.append(head.value)
        head = head.next
    return values


def reverse(head):
    """Reverse the list in place and return the new head. O(n) time, O(1) space."""
    previous = None
    current = head
    while current is not None:
        following = current.next
        current.next = previous
        previous = current
        current = following
    return previous


if __name__ == "__main__":
    assert to_list(reverse(from_list([1, 2, 3, 4]))) == [4, 3, 2, 1]
    assert to_list(reverse(from_list([]))) == []
    assert to_list(reverse(from_list([42]))) == [42]
    assert to_list(reverse(from_list(["a", "b"]))) == ["b", "a"]
    print("All tests passed.")
