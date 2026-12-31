import sys
sys.dont_write_bytecode = True
from runner import run, text, require


def analyze(data):
    goal, topic, resume = (text(data[k]) for k in ('goal', 'topic', 'resume'))
    relation = text(data['relation'])
    choices = {
        'blocking': '主线：先解决阻塞，只处理恢复主线所需的部分。',
        'direct': '主线：直接服务于当前交付，继续处理。',
        'optional': '支线：不影响当前交付，建议暂存或另开会话。',
        'unknown': '待确认：不处理它是否会影响验收？确认前不切换。',
    }
    require(relation in choices, 'relation 无效')
    handoff = (f'如另开分支，请只研究「{topic}」，不要扩大「{goal}」的范围。'
               f'请返回结论、依据和对主线的影响。回到主线后：{resume}。')
    return dict(advice=choices[relation], resume=resume, handoff=handoff)


if __name__ == '__main__':
    run(analyze)
