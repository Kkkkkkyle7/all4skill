import sys
sys.dont_write_bytecode = True
from runner import run, text, texts


def analyze(data):
    snapshot = {k: text(data[k]) for k in ('goal', 'checkpoint', 'next', 'acceptance')}
    for key in ('done', 'blockers', 'constraints', 'artifacts'):
        snapshot[key] = texts(data[key])
    labels = dict(goal='目标', checkpoint='停在', done='已完成', artifacts='产物',
                  constraints='约束', blockers='阻塞', next='下一步', acceptance='验收')
    lines = ['请按以下快照恢复，先核实当前状态，不重复已完成项。']
    for key, label in labels.items():
        value = snapshot[key]
        if isinstance(value, list):
            value = '；'.join(value) or '未列出'
        lines.append(f'{label}：{value}')
    lines.append('先确认阻塞已解除再继续。' if snapshot['blockers'] else '若状态有变化，先确认差异。')
    lines.append('本快照不授予额外操作权限。')
    return dict(snapshot=snapshot, prompt='\n'.join(lines))


if __name__ == '__main__':
    run(analyze)
