# FP3級RPGの中身（町・ステージ・魔物・問題）を、町ごとのファイル tools/tt_*.py から集める。
# 町ファイルは下の関数（TOWN / STAGE / ENEMY / m5 / sit / ident / mock / AIKO）だけを呼ぶ。
import os, glob, json
H = os.path.dirname(os.path.abspath(__file__))
DV = '2026.12.07-proto'
TOWNS, STAGES, ENEMIES, Q, AIKO_L = {}, {}, {}, [], []
ORDER = ['A1', 'A2', 'B1', 'B2', 'C1', 'C2', 'D1', 'D2', 'E1', 'E2', 'F1', 'F2']
SUBJ = dict(A='ライフプランニングと資金計画', B='リスク管理', C='金融資産運用', D='タックスプランニング', E='不動産', F='相続・事業承継', V='導入')
EG = lambda lid: 'https://laws.e-gov.go.jp/law/' + lid
NTA = lambda no: 'https://www.nta.go.jp/taxes/shiraberu/taxanswer/' + no
# 出典（問題の「根拠」に出る）。町ファイルで足りないものは、ここに足してから使う
SRC = {
    'EXAM': ('3級FP技能検定 試験概要（日本FP協会）', 'https://www.jafp.or.jp/exam/'),
    'NENKIN': ('日本年金機構', 'https://www.nenkin.go.jp/'),
    'KENPO': ('健康保険法（e-Gov法令検索）', EG('211AC0000000070')),
    'KOYO': ('雇用保険法（e-Gov法令検索）', EG('349AC0000000116')),
    'KAIGO': ('介護保険法（e-Gov法令検索）', EG('409AC0000000123')),
    'ROSAI': ('労働者災害補償保険法（e-Gov法令検索）', EG('322AC0000000050')),
    'KOKUNEN': ('国民年金法（e-Gov法令検索）', EG('334AC0000000141')),
    'KOSEINEN': ('厚生年金保険法（e-Gov法令検索）', EG('329AC0000000115')),
    'MHLW': ('厚生労働省', 'https://www.mhlw.go.jp/'),
    'HOKENHO': ('保険法（e-Gov法令検索）', EG('420AC0000000056')),
    'HOKENGYO': ('保険業法（e-Gov法令検索）', EG('407AC0000000105')),
    'JIBAI': ('自動車損害賠償保障法（e-Gov法令検索）', EG('330AC0000000097')),
    'SHIKKA': ('失火ノ責任ニ関スル法律（e-Gov法令検索）', EG('132AC0000000040')),
    'FSA': ('金融庁', 'https://www.fsa.go.jp/'),
    'NISA': ('金融庁 NISA特設ウェブサイト', 'https://www.fsa.go.jp/policy/nisa2/'),
    'YOKIN': ('預金保険機構', 'https://www.dic.go.jp/'),
    'KINSHOHO': ('金融商品取引法（e-Gov法令検索）', EG('323AC0000000025')),
    'KINSA': ('金融サービスの提供及び利用環境の整備等に関する法律（e-Gov法令検索）', EG('412AC0000000101')),
    'SHOHISHA': ('消費者契約法（e-Gov法令検索）', EG('412AC0000000061')),
    'SHOTOKU': ('所得税法（e-Gov法令検索）', EG('340AC0000000033')),
    'TAXANS': ('国税庁 タックスアンサー', 'https://www.nta.go.jp/taxes/shiraberu/taxanswer/'),
    'SOZEI': ('租税特別措置法（e-Gov法令検索）', EG('332AC0000000026')),
    'CHIHOZEI': ('地方税法（e-Gov法令検索）', EG('325AC0000000226')),
    'MINPO': ('民法（e-Gov法令検索）', EG('129AC0000000089')),
    'SHAKUCHI': ('借地借家法（e-Gov法令検索）', EG('403AC0000000090')),
    'KUBUN': ('建物の区分所有等に関する法律（e-Gov法令検索）', EG('337AC0000000069')),
    'TOKI': ('不動産登記法（e-Gov法令検索）', EG('416AC0000000123')),
    'GYOHO': ('宅地建物取引業法（e-Gov法令検索）', EG('327AC1000000176')),
    'TOSHI': ('都市計画法（e-Gov法令検索）', EG('343AC0000000100')),
    'KENCHIKU': ('建築基準法（e-Gov法令検索）', EG('325AC0000000201')),
    'NOCHI': ('農地法（e-Gov法令検索）', EG('327AC0000000229')),
    'KOJI': ('地価公示法（e-Gov法令検索）', EG('344AC0000000049')),
    'SOZOKU': ('相続税法（e-Gov法令検索）', EG('325AC0000000073')),
    'HYOKA': ('財産評価基本通達（国税庁）', 'https://www.nta.go.jp/law/tsutatsu/kihon/sisan/hyoka_new/01.htm'),
    'SHOHO': ('会社法（e-Gov法令検索）', EG('417AC0000000086')),
}
_cur = {'town': None}

def TOWN(tid, name, city, region, arrive, npcs, speaker, boss_after, intro=None):
    """tid: 'K1' など。name: 営業所の名前。city: 都市名。region: 地方名。arrive: 着いたときの文（リスト）。
    npcs: [dict(look='villager'|'villager2'|'child', talk=[...])] を3人。speaker: その町で教える人の名前。
    boss_after: ボスを倒したあとの文（リスト。文字列か [話す人, せりふ]）。"""
    _cur['town'] = tid
    TOWNS[tid] = dict(id=tid, name=name, city=city, region=region, arrive=arrive, npcs=npcs, speaker=speaker, boss_after=boss_after, intro=intro or [])

def STAGE(sid, name, enemy, lesson, core=None, clue=None, boss=False, skill=None):
    """sid: 'K1-1'〜'K1-4'、ボスは 'K1-boss'。lesson: 教える文（[話す人, せりふ] のリスト。大事な数字・語は《》で囲む）。
    core: 2回目以降に読む短いまとめ。clue: (名前, 文) の手がかり。"""
    STAGES[sid] = dict(name=name, enemy=enemy, lesson=lesson, core=core or lesson[-3:], clue=dict(name=clue[0], text=clue[1]) if clue else None, boss=boss, skill=skill)

def ENEMY(eid, name, weak, look, boss=False, tags=None, art=None):
    """eid: ローマ字の短いid。name: カタカナの魔物名（名前で中身がわかる）。weak: 弱点の分野（短く）。
    look: 見た目の説明。tags: 体に書く大きなキーワード・数字（1〜3個、各6文字以内）。
    art: 絵の指定 dict(b=形, c='#色', m=表情, p=[小物])。
      形 b：truck（トラック）doc（書類）clock（時計）sign（丸い標識）cone（三角コーン）tire（タイヤ）bottle（びん）box（荷物の箱）
            ghost（おばけ）blob（まるい生き物）stamp（はんこ）phone（電話・タブレット）car（乗用車）
      表情 m：smile / smug（にやり）/ o（おどろき）。小物 p：crown（王冠・ボス）zzz（眠い）sweat（あせ）x（大きな×）smoke（けむり）horn（つの）"""
    ENEMIES[eid] = dict(name=name, weak=weak, look=look, boss=boss, tags=tags or [], area=_cur['town'], art=art or dict(b='blob'))

def _q(id, kid, topic, stage, kind, question, choices, answer, expl, cexp, hint='', src='TAXANS', ref='', enemy=None, pool='practice', town=None, subject=None):
    town = town or _cur['town']
    assert 0 <= answer < len(choices) and len(cexp) == len(choices), id
    assert id not in {x['id'] for x in Q}, id
    t, u = SRC[src]
    Q.append(dict(id=id, pool=pool, kind=kind, enemy=enemy, mock_set=None, subject=subject or SUBJ[town[0]], topic=topic,
        knowledge_id=kid, town=town, stage=stage, difficulty=1, question=question, choices=choices, answer=answer, shuffle='all',
        hint=hint, weakness_tag=None, explanation=expl, choice_explanations=cexp, source_title=t, source_url=u, legal_reference=ref or t,
        checked_date='2026-12-07', effective_from=None, drafted_by='Claude', checked_by=None, approved_by=None, review_status='draft', data_version=DV))

def m3(id, kid, topic, stage, question, choices, ans, expl, cexp, hint='', src='TAXANS', ref=''):
    """三答択一の本番形式の問題（choices は3つ。本番どおり「（　　）にあてはまる語句」の形が多い）。stage: 1〜4。"""
    assert len(choices) == 3, id
    _q(id, kid, topic, stage, 'mcq5', question, choices, ans, expl, cexp, hint, src, ref)

def ox(id, kid, topic, stage, statement, ok, expl, cexp=None, hint='', src='TAXANS', ref=''):
    """○×式の本番形式の問題。statement は1つの文、ok は適切なら True。選択肢は「適切」「不適切」の2つになる。
    cexp: [適切を選んだときの一言, 不適切を選んだときの一言]（省略すると説明から作る）。"""
    ce = cexp or (['正しい。', '適切な文。'] if ok else ['不適切な文。', '正しい。'])
    _q(id, kid, topic, stage, 'mcq5', statement + '（適切か、不適切か）', ['適切', '不適切'], 0 if ok else 1, expl, ce, hint, src, ref)

def sit(id, kid, topic, stage, enemy, text, ch, ans, expl, ce, src='TAXANS', ref=''):
    """戦闘の場面問題（3択）。enemy はその場面の魔物のid。"""
    _q(id, kid, topic, stage, 'situation', text, ch, ans, expl, ce, '', src, ref, enemy=enemy)

def ident(enemy, stage, kid, text, ch, ans, expl, ce, src='TAXANS', ref=''):
    """魔物の正体を見抜く問題（3択）。"""
    _q('ID-' + enemy, kid, 'identify', stage, 'situation', text, ch, ans, expl, ce, '', src, ref, enemy=enemy)

def mock(id, kid, question, choices, ans, expl, cexp, src='TAXANS', ref='', town=None):
    """模試専用（冒険では出ない）。三答択一（choices 3つ）か、○×（choices=['適切', '不適切']、question は「〜（適切か、不適切か）」）。"""
    assert len(choices) in (2, 3), id
    _q(id, kid, 'mock', 0, 'mcq5', question, choices, ans, expl, cexp, '', src, ref, pool='mock', town=town)

def AIKO(topic, word, ans):
    """合言葉（ひっかけの読み方）：topic はその町の問題の topic、word は問題に出る言葉、ans は見分け方（1〜2文）。町あたり4〜5個。"""
    AIKO_L.append(dict(id='AK%s%02d' % (_cur['town'], len([a for a in AIKO_L if a['town'] == _cur['town']]) + 1), town=_cur['town'], topic=topic, word=word, ans=ans))

def load():
    for p in sorted(glob.glob(os.path.join(H, 'tt_*.py'))):
        exec(open(p).read(), globals())
    TOPIC = {}
    for x in Q:
        if x['pool'] == 'practice' and x['topic'] != 'identify': TOPIC.setdefault(x['knowledge_id'], x['topic'])
    for x in Q:
        if x['pool'] == 'mock': x['topic'] = TOPIC.get(x['knowledge_id'], x['subject'])
    return TOWNS, STAGES, ENEMIES, Q

if __name__ == '__main__':
    load()
    from collections import Counter
    print(len(TOWNS), 'towns', len(STAGES), 'stages', len(ENEMIES), 'enemies', len(Q), 'questions', Counter((x['town'], x['pool']) for x in Q))
