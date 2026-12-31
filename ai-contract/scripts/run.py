import sys
sys.dont_write_bytecode = True
from runner import run, require, texts, text


def analyze(data):
    scope = texts(data['scope'])
    approval = texts(data['approved'])
    criteria = texts(data['acceptance'])
    limit = data['max_retries']
    actions = data['actions']
    require(type(limit) is int and limit >= 0, 'max_retries 必须是非负整数')
    require(isinstance(actions, list) and actions, 'actions 应为非空数组')
    issues = []
    if not criteria:
        issues.append('补充可核对的验收条件')
    checks = []
    for item in actions:
        require(isinstance(item, dict), '动作必须是对象')
        name = text(item['action'])
        target = text(item['target'])
        retries = item['retries']
        require(type(retries) is int and retries >= 0, 'retries 必须是非负整数')
        require(':' not in name, '动作名不能含冒号')
        key = f'{name}:{target}'
        if target not in scope:
            issues.append(f'{key} 超出范围，移除或重新确认范围')
        if key not in approval:
            issues.append(f'{key} 缺少明确授权')
        if retries > limit:
            issues.append(f'{key} 计划重试 {retries} 次，超过上限 {limit}')
        checks.append(dict(action=key, retries=retries))
    return dict(verdict='暂停，先修订契约' if issues else '预检通过（不代表验收完成）',
                plan=dict(actions=checks, scope=scope, approved=approval, max_retries=limit),
                issues=issues, acceptance=criteria)


if __name__ == '__main__':
    run(analyze)
