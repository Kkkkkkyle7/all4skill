from runner import require


def validate(data, result):
    stats = result['stats']
    require(sum(stats[k] for k in ('accepted', 'pending', 'failed')) == len(data['tasks']) == stats['total'], '任务数不一致')
    require(sum(t['retries'] for t in data['tasks']) == stats['retries'], '重试次数不一致')
    require(sum(n for _, n in result['causes']) == len(result['followup']), '遗漏改进项')
