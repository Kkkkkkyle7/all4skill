from runner import require


def validate(data, result):
    require(len(result['added']) + len(result['duplicates']) == len(data['ideas']), '灵感数量不匹配')
    require(result['total'] >= len(result['added']), '总数不匹配')
