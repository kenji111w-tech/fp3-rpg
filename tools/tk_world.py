# FP3級RPG の世界データ（data/world.json）を作る。
# 中身（町・ステージ・魔物）は tt_*.py（tk_content.py で集める）、物語の骨組みは tk_story.py、町の地図は tk_city.py
import json, os
from collections import deque
import tk_content as C, tk_city as JP, tk_story as ST, tk_art as UA
H = os.path.dirname(os.path.abspath(__file__))
TOWNS, STAGES, ENEMIES, Q = C.load()
ORDER = [t for t in C.ORDER if t in TOWNS]
REVIEWED = {'V0', 'J1', 'A1', 'A2', 'B1', 'B2', 'C1', 'C2', 'D1', 'D2', 'E1', 'E2', 'F1', 'F2'}  # docs/FACTS.md と照合を終えた町（'V0','A1',…）

# ---- 地区の地図（18×16）。# 壁 R 建物 T 植木 . 空き地（魔物が出る） = 通路
# 1-4,B 現場  o 公民館（記録）  i 休憩所  h 売店  m こもれび相談所（トキ）  a,b,c 人  x 出口
YARD = """
##################
#RRRR..RRRRR..RRR#
#RRRR..RRRRR..RRR#
#.o.....i.....h..#
#================#
#.RR.RR..=..RR.R.#
#.RR.RR..=..RR.R.#
#..1.....=....a..#
#........=.......#
#.b....2.=....3..#
#.RR.RR..=..RR.R.#
#.RR.RR..=..RR.R.#
#..c.....=....4..#
#T.......=....B.T#
#........=.......#
########xx########"""
HQ = """
##################
#RRRR..RRRRR..RRR#
#RRRR..RRRRR..RRR#
#.m...o...i...h..#
#================#
#.RR.RR..=..RR.R.#
#.RR.RR..=..RR.R.#
#..1.....=....a..#
#........=.......#
#.b....2.=....3..#
#.RR.RR..=..RR.R.#
#.RR.RR..=..RR.R.#
#..c.....=....4..#
#T.......=....B.T#
#........=.......#
########xx########"""
# 2027-01-02：2と3の印は、手前（画面の下）の建物にかくれて見えなかったので、手前が空いているマスへ1つずらした（運管と同じ）
WALK = lambda c: c not in 'T~#RWX'


def grid(s, flip=False):
    g = [list(r) for r in s.strip('\n').split('\n')]
    assert all(len(r) == len(g[0]) for r in g)
    return [r[::-1] for r in g] if flip else g


def reach(mid, g, evs, start):
    Hh, Ww = len(g), len(g[0]); seen = {start}; q = deque([start])
    while q:
        x, y = q.popleft()
        for dx, dy in [(1, 0), (-1, 0), (0, 1), (0, -1)]:
            a, b = x + dx, y + dy
            if 0 <= a < Ww and 0 <= b < Hh and (a, b) not in seen and WALK(g[b][a]): seen.add((a, b)); q.append((a, b))
    for e in evs: assert (e['x'], e['y']) in seen, (mid, 'unreachable', e)


def town_map(tid, tmpl, flip, wild):
    T = TOWNS[tid]; g = grid(tmpl, flip); evs = []; spots = {}
    lab = dict(o=('office', '公民館'), i=('inn', '休憩所'), h=('shop', '売店'), m=('mentor', 'こもれび相談所'))
    for y, r in enumerate(g):
        for x, c in enumerate(r):
            if c in '1234B': g[y][x] = 'S'; evs.append(dict(x=x, y=y, type='stage', id=tid + '-' + ('boss' if c == 'B' else c)))
            elif c in lab:
                g[y][x] = 'D'; ev = dict(x=x, y=y, type='building', id=lab[c][0], label=lab[c][1])
                if c == 'i': ev['price'] = 0
                evs.append(ev)
            elif c in 'abc': g[y][x] = '.'; spots[c] = (x, y)
            elif c == 'x':
                g[y][x] = '='; ev = dict(x=x, y=y, type='exit', to='city', tx=0, ty=0)
                if not any(e['type'] == 'exit' for e in evs): ev.update(label='町へ', short='町へ')
                evs.append(ev)
    npcs = [dict(n) for n in T['npcs']]
    if npcs: npcs[0]['aiko'] = tid
    for n, c in zip(npcs, 'abc'): n['x'], n['y'] = spots[c]
    reach(tid, g, evs, next((e['x'], e['y']) for e in evs if e['type'] == 'exit'))
    return dict(arrive=T['arrive'], name=f"{T['name']}", tiles=[''.join(r) for r in g], encounter=True, encTiles=['.'],
                indoor=None, modern=True, bgm='town_law', wild=wild, wildPre=['nemuke'], events=evs, npcs=npcs)


def city_map(stops):
    g = JP.build(); evs = []
    def free_near(x, y):
        for dx, dy in [(0, 1), (1, 0), (-1, 0), (0, -1), (1, 1), (-1, 1), (1, -1), (-1, -1)]:
            a, b = x + dx, y + dy
            if 0 <= b < len(g) and 0 <= a < len(g[0]) and g[b][a] in '=B': return a, b
        raise AssertionError(('no road near', x, y))
    land = {}
    for key, (x, y) in JP.CITY.items():
        mid = 'hq' if key == 'hq' else 't' + key
        if mid not in stops: continue
        g[y][x] = 'D'; T = TOWNS[C.ORDER[0] if key == 'hq' else key]
        need = stops[mid]; lab = T['city']
        ev = dict(x=x, y=y, type='exit', to=mid, label=lab, short=lab)
        if need: ev.update(need=need, needmsg=f"（{T['name']}へは、前の地区の事件を解決してから行こう）")
        evs.append(ev); land[mid] = free_near(x, y)
    return g, evs, land


def build():
    maps = {}
    wild_all = [e for e, v in ENEMIES.items() if not v['boss']]
    stops = {}
    for i, t in enumerate(ORDER):
        mid = 'hq' if t == C.ORDER[0] else 't' + t
        stops[mid] = None if i == 0 else ORDER[i - 1] + '-boss'
        own = [e for e, v in ENEMIES.items() if v['area'] == t and not v['boss']]
        maps[mid] = town_map(t, HQ if t == C.ORDER[0] else YARD, i % 2 == 1, own)
    g, evs, land = city_map(stops)
    for mid, M in maps.items():
        for ex in [e for e in M['events'] if e['type'] == 'exit']: ex['tx'], ex['ty'] = land[mid]
    for e in evs:
        if e['type'] == 'exit' and e['to'] in maps:
            back = next(x for x in maps[e['to']]['events'] if x['type'] == 'exit'); e['tx'], e['ty'] = back['x'], back['y'] - 1
    maps['city'] = dict(name='こもれび市', tiles=[''.join(r) for r in g], encounter=True, encTiles=['.'], modern=True, overworld=True,
                         bgm='field', wild=wild_all, wildPre=['nemuke'], events=evs, npcs=[],
                         arrive=['こもれび市の通りに出た。', '（地区の看板に入ると、その地区に着く。川の南へは橋をわたる）'])
    stages = {}
    for t in ORDER:
        for k in ['1', '2', '3', '4', 'boss']:
            sid = f'{t}-{k}'; S = STAGES[sid]
            d = dict(name=S['name'], need=None if k == '1' else (f'{t}-4' if k == 'boss' else f'{t}-{int(k) - 1}'), enemy=S['enemy'], lesson=S['lesson'], core=S['core'])
            if S['clue']: d['clue'] = S['clue']
            if S['boss']: d['boss'] = True
            if S['skill']: d['skill'] = S['skill']
            elif k in ('1', '3'): d['skill'] = ST.SK[t][0 if k == '1' else 3]
            stages[sid] = d
    # 魔物の強さ：町の順に強くなる
    enemies = {}
    for e, v in ENEMIES.items():
        n = ORDER.index(v['area']) if v['area'] in ORDER else 0
        pool = [q['id'] for q in Q if q.get('enemy') == e and q['topic'] != 'identify']
        hp = 50 + n * 14; atk = 8 + n
        if v['boss']: hp, atk = hp * 2 + 40, atk + 2
        if v['area'] == 'V0': hp, atk = 14, 5
        enemies[e] = dict(name=v['name'], hp=hp, atk=atk, exp=26 + n * 8 + (90 if v['boss'] else 0), gold=8 + n * 2 + (40 if v['boss'] else 0),  # お金が余らないように（テストプレイ 12-23）
                          regen=0 if v['area'] == 'V0' else 8 + n, tele=2, big=14 + n // 2, pool=pool, weak=v['weak'], area=v['area'], **{'def': 2 + n // 2})
        if v['boss']: enemies[e]['boss'] = True
        enemies[e]['look2'] = dict(UA.A.get(e, v['art']), tags=v['tags'][:3])
        if v['boss'] and 'crown' not in enemies[e]['look2'].get('p', []): enemies[e]['look2']['p'] = list(enemies[e]['look2'].get('p', [])) + ['crown']
    # ボスの正体を見抜く問題（町の範囲から自動で作る）
    bosses = [(e, v) for e, v in ENEMIES.items() if v['boss']]
    for i, (e, v) in enumerate(bosses):
        if any(q['id'] == 'ID-' + e for q in Q): continue
        # 不正解はほかのボスの弱点から、正解と長さの近い2つ（長さで正解が分からないように）
        others = sorted((b[1]['weak'] for b in bosses if b[0] != e and b[1]['weak'] != v['weak']), key=lambda w: (abs(len(w) - len(v['weak'])), w))[:2]
        T = TOWNS[v['area']]; kid = next(q['knowledge_id'] for q in Q if q['town'] == v['area'] and q['pool'] == 'practice' and q['topic'] != 'identify')
        Q.append(dict(next(q for q in Q if q['town'] == v['area']), id='ID-' + e, kind='situation', enemy=e, topic='identify', knowledge_id=kid, stage=4, pool='practice',
                      question=f"{v['name']}が立ちはだかった！ {T['name']}で学んだことが試される……。この魔物の弱点は？", choices=[v['weak']] + others, answer=0, shuffle='all', hint='',
                      explanation=f"{T['name']}で学んだ「{v['weak']}」が弱点。", choice_explanations=['正しい。', 'ほかの地区の範囲。', 'ほかの地区の範囲。']))
    # 本番模試の回（mock_set）：分野ごとに必要な数ずつ、1回目から順に割りあてる（足りない回は作らない）
    import json as _j
    parts = _j.load(open(os.path.join(H, '..', 'data', 'config', 'exam.json')))['forms']['honban']['parts']
    import re as _r
    by = {sj: sorted([q for q in Q if q['pool'] == 'mock' and q['subject'] == sj], key=lambda q: (int(_r.findall(r'\d+$', q['id'])[0]), q['id'])) for sj in parts}
    nset = min(len(v) // parts[sj] for sj, v in by.items())
    for sj, v in by.items():  # FP：○×と三択を、各回に半分ずつ（分野ごとに○×5・三択5）
        for kind in (True, False):  # 町ごとに交互に分け、2つの町で回をずらす（各回とも両方の町から出る）
            towns = sorted({q['town'] for q in v})
            for j, tw in enumerate(towns):
                w = sorted([q for q in v if q['town'] == tw and (q['choices'] == ['適切', '不適切']) == kind], key=lambda q: q['id'])
                for i, q in enumerate(w): q['mock_set'] = ((i + j * max(1, nset // 2)) % nset) + 1 if nset else None
    js = sorted([q for q in Q if q['pool'] == 'mock' and q['town'] == 'J1'], key=lambda q: q['id'])  # 実技：20問ずつ1回分
    for i, q in enumerate(js): q['mock_set'] = i // 20 + 1 if i // 20 < len(js) // 20 else None
    print('本番模試', nset, '回分')
    print('実技模試', len(js) // 20, '回分')
    W = dict(maps=maps, start=dict(map='hq', x=8, y=8, night=False, inn=dict(map='hq', x=9, y=4)),
             stages=stages, enemies=enemies, mysteries={}, **ST.world(TOWNS, ORDER, ENEMIES))
    # 現場の「絵で見る」（stages[*].pics）は、今の world.json に付けてあるものを引きつぐ（ここでは作らない）
    try:
        old = json.load(open(os.path.join(H, '..', 'data', 'world.json')))['stages']
        for sid, st in W['stages'].items():
            if old.get(sid, {}).get('pics'): st['pics'] = old[sid]['pics']
    except FileNotFoundError: pass
    json.dump(W, open(os.path.join(H, '..', 'data', 'world.json'), 'w'), ensure_ascii=False, indent=1)
    # 町ごとに docs/FACTS.md（公式資料で確認した事実）と照合したら REVIEWED に入れる
    for q in Q:
        if q['town'] in REVIEWED: q.update(review_status='verified', checked_by='Claude（docs/FACTS.md の公式資料と照合）', checked_date='2026-12-07')
    # 場面問題（3択）の選択肢の書き出し「その通り、」「そうだ、」「いや、」は答えの手がかりになるので取る
    import re as _re2
    for q in Q:
        if q['kind'] == 'situation':
            q['choices'] = [(_re2.sub(r'^(その通り|そのとおり|そうだ|いや)[、。！,]\s*', '', c) or c) for c in q['choices']]
    json.dump({'data_version': C.DV, 'questions': Q}, open(os.path.join(H, '..', 'data', 'questions.json'), 'w'), ensure_ascii=False, indent=1)
    print('maps', len(maps), 'stages', len(stages), 'enemies', len(enemies), 'questions', len(Q))


if __name__ == '__main__':
    build()
