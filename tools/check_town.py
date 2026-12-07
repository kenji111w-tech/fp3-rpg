# 町ファイルの点検：python3 tools/check_town.py J1 [J2 ...]（引数なしなら全部）
import sys, os, re, collections
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import tk_content as C
T, S, E, Q = C.load()
towns = sys.argv[1:] or [t for t in C.ORDER if t in T]
bad = []
for t in towns:
    if t not in T: bad.append((t, 'TOWN がない')); continue
    for k in ['1', '2', '3', '4', 'boss']:
        sid = f'{t}-{k}'
        if sid not in S: bad.append((sid, 'STAGE がない')); continue
        st = S[sid]
        if st['enemy'] not in E: bad.append((sid, '魔物がない', st['enemy']))
        if not any('《' in (l[1] if isinstance(l, list) else l) for l in st['lesson']): bad.append((sid, 'lesson に《》がない'))
    qs = [q for q in Q if q['town'] == t]
    c = collections.Counter((q['stage'], q['kind'], q['pool']) for q in qs)
    for st in [1, 2, 3, 4]:
        if c[(st, 'mcq5', 'practice')] < 4: bad.append((t, f'stage{st} の m5 が少ない', c[(st, 'mcq5', 'practice')]))
        if c[(st, 'situation', 'practice')] < 4: bad.append((t, f'stage{st} の sit が少ない', c[(st, 'situation', 'practice')]))
    boss = S.get(f'{t}-boss', {}).get('enemy')
    if len([q for q in qs if q['enemy'] == boss]) < 5: bad.append((t, 'ボスの sit が5問より少ない'))
    if len([q for q in qs if q['pool'] == 'mock']) < 8: bad.append((t, 'mock が8問より少ない'))
    for e, v in E.items():
        if v['area'] == t and not v['boss'] and not any(q['enemy'] == e and q['topic'] == 'identify' for q in qs): bad.append((t, 'ident がない', e))
    for q in qs:
        L = [len(x) for x in q['choices']]
        if L[q['answer']] > max(l for i, l in enumerate(L) if i != q['answer']) * 1.3 + 2: bad.append((q['id'], '正解だけ長い', L))
        if q['kind'] == 'mcq5' and len(q['choices']) not in (2, 3): bad.append((q['id'], 'ox は2択・m3/mock は3択'))
        if q['kind'] == 'mcq5' and len(q['choices']) == 2 and q['choices'] != ['適切', '不適切']: bad.append((q['id'], 'ox の選択肢'))
        if q['kind'] == 'situation' and len(q['choices']) != 3: bad.append((q['id'], 'sit/ident は3択'))
    if len([a for a in C.AIKO_L if a['town'] == t]) < 3: bad.append((t, 'AIKO が3個より少ない'))
print('問題', len([q for q in Q if q['town'] in towns]), '／指摘', len(bad))
for b in bad[:60]: print(' ', b)
sys.exit(1 if bad else 0)
