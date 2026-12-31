from runner import require


def validate(d, pairs):
    require(len(pairs) == 2, '缺少明暗主题')
    for body, button, brand in pairs:
        require(4.5 <= min(body, button) and max(body, button, brand) <= 21 and brand >= 1, '对比度检查未通过')
