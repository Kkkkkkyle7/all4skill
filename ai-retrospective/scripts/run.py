import sys
sys.dont_write_bytecode = True
from collections import Counter
from runner import run, require, text


def analyze(data):
    require(data.get('authorized') is True, '需用户明确授权本批任务复盘')
    tasks = data['tasks']
    require(isinstance(tasks, list) and tasks, 'tasks 应为非空数组')
    counts = Counter()
    causes = Counter()
    retries = 0
    followup = []
    seen = set()
    for task in tasks:
        require(isinstance(task, dict), '任务应为对象')
        key = text(task['id'])
        require(key not in seen, '任务 id 重复')
        seen.add(key)
        status = text(task['status'])
        require(status in ('accepted', 'failed', 'pending'), 'status 无效')
        n = task['retries']
        require(type(n) is int and n >= 0, 'retries 必须是非负整数')
        counts[status] += 1
        retries += n
        if status != 'accepted' or n:
            reason = text(task['reason'])
            causes[reason] += 1
            followup.append(dict(id=key, status=status, reason=reason, improvement=text(task['improvement'])))
    stats = dict(total=len(tasks), accepted=counts['accepted'], failed=counts['failed'],
                 pending=counts['pending'], retries=retries,
                 acceptance_rate=f"{counts['accepted'] / len(tasks):.1%}")
    return dict(stats=stats, causes=causes.most_common(), followup=followup)


if __name__ == '__main__':
    run(analyze)
