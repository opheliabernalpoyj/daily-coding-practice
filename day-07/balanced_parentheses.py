"""Day 7: balanced parentheses with a stack.

用栈判断字符串中的圆括号、方括号、花括号是否正确配对。
"""


def is_balanced(text: str) -> bool:
    pairs = {")": "(", "]": "[", "}": "{"}
    stack = []
    for char in text:
        if char in "([{":
            stack.append(char)
        elif char in ")]}":
            if not stack or stack.pop() != pairs[char]:
                return False
    return not stack


if __name__ == "__main__":
    for sample in ["()[]{}", "([{}])", "(]", "([)]", ""]:
        print(f"{sample!r} -> {is_balanced(sample)}")

    assert is_balanced("()[]{}") is True
    assert is_balanced("([{}])") is True
    assert is_balanced("a + (b * [c - {d}])") is True
    assert is_balanced("(]") is False
    assert is_balanced("([)]") is False
    assert is_balanced("(") is False
    assert is_balanced(")") is False
    assert is_balanced("") is True
    print("All checks passed.")
