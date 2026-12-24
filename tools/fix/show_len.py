# check_length の「目立って長い」（正解 ≥ ほかの最大×1.3 かつ 5字以上長い）を町ごとに出す。--longest で「正解が一番長い」も出す
import json, sys
args = [a for a in sys.argv[1:] if not a.startswith('--')]; longest = '--longest' in sys.argv
Q = json.load(open('data/questions.json'))['questions']
for q in Q:
    if q['town'] not in args: continue
    a = len(q['choices'][q['answer']]); o = max(len(c) for i, c in enumerate(q['choices']) if i != q['answer'])
    if (a >= o * 1.3 and a - o >= 5) or (longest and a > o):
        print(f"{q['id']} need>{max(a / 1.3, a - 5):.0f}{' (longest)' if not (a >= o * 1.3 and a - o >= 5) else ''} | {q['question'][:50]}")
        for k, c in enumerate(q['choices']): print('   ', '*' if k == q['answer'] else ' ', c, '|', (q.get('choice_explanations') or [''] * 9)[k])
