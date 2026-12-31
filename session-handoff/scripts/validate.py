from runner import require


def validate(data, result):
    for value in result['snapshot'].values():
        items = value if isinstance(value, list) else [value]
        require(all(item in result['prompt'] for item in items), '恢复提示缺少必要字段')
