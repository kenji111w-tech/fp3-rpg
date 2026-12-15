# 「絵で見る」の絵（自作の SVG）とたとえ → data/pics.json
# 定義・数字は公的資料で確かめたものだけ（docs/FACTS.md）
import json, pathlib

W, H = 240, 150
SKY, LINE = '#eef4fb', '#3a3a48'
def svg(body, alt):
    return f'<svg viewBox="0 0 {W} {H}" class="pic-svg" role="img" aria-label="{alt}"><rect width="{W}" height="{H}" fill="{SKY}"/>' + body + '</svg>'
def label(x, y, t, size=11, col='#222', anchor='middle', bold=True):
    return f'<text x="{x}" y="{y}" font-size="{size}" fill="{col}" text-anchor="{anchor}" font-weight="{"bold" if bold else "normal"}" font-family="sans-serif">{t}</text>'
PICS = []
def add(id, group, name, short, analogy, point, body, src):
    PICS.append(dict(id=id, group=group, name=name, short=short, analogy=analogy, point=point, svg=svg(body, name), src=src))

# 1 外貨預金の TTS・TTB（全国銀行協会）
body = (label(120, 16, '1ドルの値段（例）', 11, '#1d3d6b')
        + '<line x1="30" y1="30" x2="30" y2="110" stroke="#3a3a48" stroke-width="1.5"/>'
        + ''.join(f'<line x1="26" y1="{y}" x2="34" y2="{y}" stroke="#3a3a48"/>' + label(40, y + 4, t, 11, c, 'start') + label(98, y + 4, d, 9.5, '#333', 'start', False)
                  for y, t, c, d in ((40, 'TTS 151円', '#b0301a', '円→ドルにかえる（預ける）'), (70, 'TTM 150円', '#555', 'まん中の値段（仲値）'), (100, 'TTB 149円', '#1a6a2a', 'ドル→円にもどす（引き出す）')))
        + label(120, 128, 'ドルを買うときは高く、売るときは安く', 10.5)
        + label(120, 144, '差（1円ずつ）が為替手数料', 10, '#b0301a'))
add('ttsttb', '外貨のきまり', '外貨預金のTTS・TTB', 'かえるときは高く、もどすときは安く',
    '旅行で両替するときのように、銀行で円をドルにかえる値段（TTS）は高め、ドルを円にもどす値段（TTB）は安めです。そのあいだの差が為替手数料です。',
    '円→外貨はTTS、外貨→円はTTB。例：TTS151円・TTB149円で1万ドル預けると151万円が必要。外貨預金は預金保険の対象外。',
    body, '全国銀行協会「外貨預金の特徴を知る」（TTS・TTB、為替手数料、預金保険の対象外）。docs/FACTS.md')


# 2 6つの係数（何から何を求めるか）
rows = [('終価', '今のお金', '将来いくら'), ('現価', '将来の目標', '今いくら必要'), ('年金終価', '毎年の積立', '将来いくら'),
        ('減債基金', '将来の目標', '毎年いくら積立'), ('資本回収', '今のお金', '毎年の取りくずし額'), ('年金現価', '毎年受け取る額', '今いくら必要')]
body = label(120, 13, '6つの係数：何から → 何を求める', 10.5, '#1d3d6b')
for i, (n, a, b) in enumerate(rows):
    y = 18 + i * 19; col = '#dbe8f6' if i % 2 == 0 else '#fff'
    body += (f'<rect x="4" y="{y}" width="232" height="18" fill="{col}"/>' + label(8, y + 13, n, 10, '#b0301a', 'start')
             + label(60, y + 13, a, 9, '#333', 'start', False) + label(130, y + 13, '→', 10, '#555') + label(138, y + 13, b, 9, '#1d3d6b', 'start'))
body += label(120, 146, '「年金」がつくと、毎年の額が出てくる', 10, '#333')
add('keisu', 'お金の計算', '6つの係数', '何から何を求めるか',
    '料理のレシピの「何人分→材料いくつ」のように、手もとの数字（今のお金・目標・毎年の額）に係数をかけて、知りたい数字を出します。',
    '今の元本→将来は終価、目標→今の元本は現価、毎年の積立→将来は年金終価、目標→毎年の積立は減債基金、今の元本→毎年の取りくずしは資本回収、毎年の受取→今の元本は年金現価。',
    body, '複利の式（docs/FACTS.md：年2%・10年の6つの係数を計算で確認）、大和証券 ライフプランコラム（6つの係数の名前）')


# 3 元利均等と元金均等
def bars(x0, totals, label_t, col):
    o = label(x0 + 50, 30, label_t, 11, '#b0301a')
    for i, (t, intr) in enumerate(totals):
        x = x0 + i * 22; o += f'<rect x="{x}" y="{120-t}" width="16" height="{t-intr}" fill="{col}"/><rect x="{x}" y="{120-intr}" width="16" height="{intr}" fill="#f2a33a"/>'
    return o + f'<line x1="{x0-4}" y1="120" x2="{x0+106}" y2="120" stroke="#3a3a48"/>'
body = (bars(14, [(70, 30), (70, 25), (70, 20), (70, 15), (70, 10)], '元利均等', '#3b6aa8')
        + bars(128, [(80, 30), (75, 25), (70, 20), (65, 15), (60, 10)], '元金均等', '#3b6aa8')
        + label(64, 136, '毎回の返済額が同じ', 9, '#333', 'middle', False) + label(178, 136, '返済額がだんだん減る', 9, '#333', 'middle', False)
        + '<rect x="60" y="140" width="8" height="8" fill="#f2a33a"/>' + label(72, 148, '利息', 8.5, '#333', 'start', False)
        + '<rect x="110" y="140" width="8" height="8" fill="#3b6aa8"/>' + label(122, 148, '元金', 8.5, '#333', 'start', False))
add('hensai', 'お金の計算', '元利均等と元金均等', '返済額は同じ？減る？',
    '元利均等は、家賃のように毎月の支払いが同じで家計の予定を立てやすく、元金均等は最初の支払いが多いかわりに、だんだん減っていきます。',
    '元利均等は返済額が一定。元金均等は返済額が減っていき、総返済額が少ない。',
    body, '全国銀行協会（元利均等は返済額一定、元金均等は返済額が減っていき総返済額が少ない）。docs/FACTS.md')


# 4 相関係数と分散投資
def mini(x, y, pts1, pts2, t):
    o = f'<rect x="{x}" y="{y}" width="70" height="50" fill="#fff" stroke="#999"/>'
    p1 = ' '.join(f'{x+5+i*12},{y+45-v}' for i, v in enumerate(pts1)); p2 = ' '.join(f'{x+5+i*12},{y+45-v}' for i, v in enumerate(pts2))
    return o + f'<polyline points="{p1}" fill="none" stroke="#3b6aa8" stroke-width="2"/><polyline points="{p2}" fill="none" stroke="#d26a4a" stroke-width="2"/>' + label(x + 35, y + 64, t, 9.5, '#1d3d6b')
body = (label(120, 14, '2つの資産の値動き', 10.5, '#1d3d6b')
        + mini(6, 24, [10, 25, 15, 32, 20, 38], [12, 27, 17, 34, 22, 40], '＋1に近い')
        + mini(85, 24, [10, 30, 12, 34, 16, 30], [20, 32, 14, 22, 36, 18], '0くらい')
        + mini(164, 24, [10, 25, 15, 32, 20, 38], [38, 23, 33, 16, 28, 10], '−1に近い')
        + label(43, 100, '同じ動き', 9, '#333', 'middle', False) + label(199, 100, '逆の動き', 9, '#333', 'middle', False)
        + label(120, 124, '相関係数は −1 〜 ＋1', 11, '#1d3d6b')
        + label(120, 142, '相関が低いものを組み合わせると、リスクが減る', 9.5, '#b0301a'))
add('soukan', '運用のきまり', '相関係数と分散投資', '同じ動き？逆の動き？',
    '晴れの日に売れるアイスと、雨の日に売れる傘の店を両方持つと、天気がどうでも売り上げがならされます。値動きのちがう資産を組み合わせるのが分散投資です。',
    '相関係数は−1から+1。+1に近いほど同じ方向、−1は全く逆の動き。相関係数が低い資産を組み合わせると価格変動リスクを効率的に減らせる。',
    body, 'GPIF「分散投資の意義」・用語集（docs/FACTS.md）')

out = pathlib.Path(__file__).resolve().parent.parent / 'data' / 'pics.json'
out.write_text(json.dumps(PICS, ensure_ascii=False, indent=1) + '\n')
print('wrote', len(PICS), 'pics ->', out)
