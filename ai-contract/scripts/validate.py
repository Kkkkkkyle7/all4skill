from runner import require


def validate(data, result):
    plan = result['plan']
    allowed = bool(result['acceptance']) and all(
        row['action'] in plan['approved'] and row['action'].split(':', 1)[1] in plan['scope']
        and row['retries'] <= plan['max_retries'] for row in plan['actions'])
    require(len(plan['actions']) == len(data['actions']), '遗漏动作')
    require(allowed == (not result['issues']) == result['verdict'].startswith('预检通过'), '结论与计划不符')
