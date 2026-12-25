# 攻略サイトの、このゲームだけの設定（tools/guide/build.py が読む）
GAME = 'FP3級RPG'
GOAL = 'ゲームの目的：商店街の「こもれび相談所」の新人として、町のくらしとお金の相談を解決しながら、FP3級の知識を学ぶ。'
FLOW = '進め方：通りの現場に入る → 授業を聞く → 魔物と戦う（問題に答える）→ 手がかりを集める → ボスを倒す → こもれび市の道を通って次の通りへ。'
IDENTIFY = 'まことの鏡'   # 正体を見抜くとくぎ（ほかに 保険証券・債券の利回り・退職所得控除・相続人）
GUARD = '年金の盾'         # 予告中に身構えるとくぎ（ほかに NISA・登記の盾・財産評価）
TUTORIAL = 'はじまり（チュートリアル）'
WHERE_TUTORIAL = 'チュートリアルなど'
ASK = 'こまったら、こもれび相談所の所長トキや、町の人に話しかけると、次に行く所を教えてくれます。'
EXIT_NOTE = 'こもれび市の道の行き先（通り）は、前の通りのボスを倒すと行けるようになります。'
CHART_SKIP = ('city',)
INN = '休憩所'
SHOP = '売店'
ATTACK = '○×・3択'
SPELL = '本番と同じ形（○×か3択）'

REGIONS = [
    ('A', 'ライフプランニングと資金計画の通り', 'ライフプランの手法・社会保険（医療・介護・雇用・労災）・公的年金・企業年金とiDeCo・教育資金と住宅ローン。', ['hq', 'city', 'tA2']),
    ('B', 'リスク管理の通り', '保険のしくみ・生命保険と特約・損害保険（火災・地震・自動車）・第三分野・保険と税金。', ['tB1', 'tB2']),
    ('C', '金融資産運用の通り', '経済と金融の基本・預貯金・債券・株式・投資信託・外貨建て商品・NISA・セーフティネット。', ['tC1', 'tC2']),
    ('D', 'タックスプランニングの通り', '所得税のしくみ・各種の所得・損益通算・所得控除・税額控除・確定申告・住民税。', ['tD1', 'tD2']),
    ('E', '不動産の通り', '不動産の取引・登記と価格・借地借家法・都市計画法と建築基準法・不動産の税金・有効活用。', ['tE1', 'tE2']),
    ('F', '相続・事業承継の通り', '贈与と贈与税・相続人と相続分・遺産分割と遺言・相続税の計算・財産の評価。', ['tF1', 'tF2']),
]

STUDY_GROUPS = [('ライフプランニングと資金計画', ['A1', 'A2']), ('リスク管理', ['B1', 'B2']), ('金融資産運用', ['C1', 'C2']),
                ('タックスプランニング', ['D1', 'D2']), ('不動産', ['E1', 'E2']), ('相続・事業承継', ['F1', 'F2'])]

# 攻略サイトの図（ステージIDごと）。数字は docs/FACTS.md（民法900条）で確かめたもの
def _share_fig():
    x0, w = 104, 232
    rows = [('配偶者と子', 1/2, '1/2', '子 1/2', '#c8dbf3', '#f9d9b5'), ('配偶者と親', 2/3, '2/3', '親 1/3', '#c8dbf3', '#d8ecb8'),
            ('配偶者と兄弟姉妹', 3/4, '3/4', '1/4', '#c8dbf3', '#e3dcf2')]
    o = ['<svg viewBox="0 0 340 140" role="img" aria-label="法定相続分" style="width:100%;max-width:520px;display:block;margin:8px auto">',
         '<style>.s{font:11px sans-serif;fill:#333}.b{font:bold 11px sans-serif;fill:#222}.w{font:bold 12px sans-serif;fill:#222}</style>',
         f'<text class="s" x="{x0}" y="12">青＝配偶者の分</text>']
    for i, (name, f, la, lb, c1, c2) in enumerate(rows):
        y = 22 + i * 38
        o.append(f'<text class="b" x="4" y="{y+17}">{name}</text>')
        o.append(f'<rect x="{x0}" y="{y}" width="{w*f:.1f}" height="26" fill="{c1}" stroke="#3b6aa8"/>')
        o.append(f'<rect x="{x0+w*f:.1f}" y="{y}" width="{w*(1-f):.1f}" height="26" fill="{c2}" stroke="#666"/>')
        o.append(f'<text class="w" x="{x0+w*f/2:.1f}" y="{y+18}" text-anchor="middle">配偶者 {la}</text><text class="w" x="{x0+w*f+w*(1-f)/2:.1f}" y="{y+18}" text-anchor="middle">{lb}</text>')
    o.append('</svg>')
    return ''.join(o)

FIGURES = {
    'F1-3': [('図：法定相続分', _share_fig(), '親は「直系尊属」のこと。同じ順位の人が何人かいれば、その分を人数で等しく分けます（父母の片方だけ同じ兄弟姉妹は半分）。')],
}
# 絵と要点（data/pics.json。ゲームの「絵で見る」と同じ絵）
import json as _json, pathlib as _pl
_R = _pl.Path(__file__).resolve().parents[2]
_PICS = {f['id']: f for f in _json.loads((_R / 'data' / 'pics.json').read_text())}
for _sid, _st in _json.loads((_R / 'data' / 'world.json').read_text())['stages'].items():
    for _k in _st.get('pics', []):
        _f = _PICS[_k]; FIGURES.setdefault(_sid, []).append((f"絵：{_f['name']}（{_f['short']}）", _f['svg'], f"ひとことで：{_f['analogy']}　覚えるポイント：{_f['point']}"))

# 分野（topic）が oboe.js の __OTHER にあるときに出す予備のこつ（build.py の tip_for が使う）
OTHER_TIP = None  # この本では __OTHER が空なので使わない
