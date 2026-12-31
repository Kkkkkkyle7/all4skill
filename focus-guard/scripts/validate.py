from runner import require


def validate(data, result):
    require(all(data[k].strip() in result['handoff'] for k in ('goal', 'topic', 'resume')), '交接遗漏')
    require(('支线' in result['advice']) == (data['relation'].strip() == 'optional'), '支线判断不一致')
