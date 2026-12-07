# Day 7: Balanced Parentheses

用栈判断字符串中的圆括号、方括号、花括号是否正确配对。

## 做法

- 遇到左括号就入栈；
- 遇到右括号就弹出栈顶，检查是否与之配对，不配对或栈为空即返回 `False`；
- 全部字符处理完后，栈为空说明完全配对，返回 `True`。

## 运行方法

```bash
python3 day-07/balanced_parentheses.py
```

内置 `assert` 自测通过后会打印 `All checks passed.`。
