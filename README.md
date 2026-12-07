# pairwise-answer-confidence-refuse

## 领域

应用开发

## 主题

回答置信度与拒答

## 说明

回答按分级、依据按校验、未知按拒答。

## 目录

- `ai/__init__.py`
- `ai/confidence.py`：15 个待实现函数，当前全部抛出 `NotImplementedError`
- `tests/test_confidence.py`：15 个参数化用例
- `conftest.py`：把仓库根目录加入 `sys.path`

## 运行

```bash
python -m pytest -q
```

初始状态：15 个用例全部失败。
