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


# 5 公的年金の加入者（第1号〜第3号）
body = (label(120, 14, '公的年金の入り方（20歳以上60歳未満）', 10, '#1d3d6b')
        + '<rect x="96" y="28" width="70" height="30" fill="#f2c46a" stroke="#3a3a48"/>' + label(131, 47, '厚生年金', 10)
        + '<rect x="16" y="58" width="220" height="30" fill="#9ac48a" stroke="#3a3a48"/>' + label(126, 77, '国民年金（みんなが入る1階）', 10)
        + label(48, 104, '第1号', 10, '#b0301a') + label(48, 118, '自営業者・学生', 8.5, '#333', 'middle', False)
        + label(131, 104, '第2号', 10, '#b0301a') + label(131, 118, '会社員・公務員', 8.5, '#333', 'middle', False)
        + label(202, 104, '第3号', 10, '#b0301a') + label(202, 118, '第2号の妻・夫', 8.5, '#333', 'middle', False)
        + label(202, 130, '（扶養される人）', 8, '#333', 'middle', False)
        + label(120, 146, '会社員・公務員は2階（厚生年金）にも入る', 9.5, '#1d3d6b'))
add('nenkin', '年金と保険', '公的年金の加入者', '1階は全員、2階は会社員',
    '2階建ての家のように、1階の国民年金にはみんなが入り、会社員・公務員はその上の2階（厚生年金）にも入ります。',
    '20歳以上60歳未満は国民年金、会社員・公務員は厚生年金にも加入。第1号＝自営業者・学生等、第2号＝会社員・公務員、第3号＝第2号の被扶養配偶者（本人負担なし）。',
    body, '国民年金法 第7条（docs/FACTS.md）')

# 6 地震保険の保険金額
body = (label(120, 14, '地震保険は火災保険にセット', 10.5, '#1d3d6b')
        + '<rect x="20" y="30" width="200" height="22" fill="#c9d2de" stroke="#3a3a48"/>' + label(120, 46, '火災保険 2,000万円', 10)
        + '<rect x="20" y="62" width="60" height="22" fill="#f2a33a" stroke="#3a3a48"/>' + '<rect x="80" y="62" width="40" height="22" fill="#fde2d8" stroke="#3a3a48" stroke-dasharray="3 2"/>'
        + label(50, 77, '600万', 9) + label(100, 77, '〜1,000万', 8.5) + label(126, 77, '← 30〜50%', 9.5, '#b0301a', 'start')
        + label(120, 108, '上限：建物 5,000万円・家財 1,000万円', 10.5, '#1d3d6b')
        + label(120, 126, '地震保険だけでは入れない（途中から付けられる）', 9, '#333', 'middle', False)
        + label(120, 144, '地震が原因の火事は、地震保険で', 9.5, '#b0301a'))
add('jishin', '年金と保険', '地震保険の保険金額', '火災保険の30〜50%',
    'セットメニューのおまけのように、地震保険は火災保険にくっつけて入ります。金額は火災保険の半分までです。',
    '単独では入れず火災保険にセット（途中から付けられる）。保険金額は火災保険の30〜50%、上限は建物5,000万円・家財1,000万円。',
    body, '地震保険に関する法律、日本損害保険協会 そんがいほけん相談室（docs/FACTS.md）')

# 7 退職所得控除：勤続年数と控除額（20年までは1年40万円、20年超は1年70万円）
X = lambda y: 34 + y * 6.2        # 0〜30年
Y = lambda m: 118 - m * 0.055     # 0〜1,500万円
body = label(120, 14, '勤続年数と退職所得控除額', 10.5, '#1d3d6b')
body += f'<line x1="{X(0)}" y1="{Y(0)}" x2="{X(31)}" y2="{Y(0)}" stroke="#3a3a48" stroke-width="1.2"/><line x1="{X(0)}" y1="{Y(0)}" x2="{X(0)}" y2="22" stroke="#3a3a48" stroke-width="1.2"/>'
body += f'<polyline points="{X(2)},{Y(80)} {X(20)},{Y(800)} {X(30)},{Y(1500)}" fill="none" stroke="#b0301a" stroke-width="2.4"/>'
body += f'<line x1="{X(20)}" y1="{Y(800)}" x2="{X(20)}" y2="{Y(0)}" stroke="#888" stroke-dasharray="3 3"/>'
body += (label(X(11), Y(400) - 10, '1年 40万円', 9.5, '#1d3d6b') + label(X(17), Y(1250), '1年 70万円', 9.5, '#1d3d6b')
         + label(X(20) + 4, Y(800) + 14, '800万円', 9, '#333', 'start', False) + label(X(30) - 8, Y(1500) + 6, '1,500万円', 9, '#333', 'end', False)
         + label(X(20), Y(0) + 13, '20年', 9, '#333') + label(X(30), Y(0) + 13, '30年', 9, '#333') + label(X(0), Y(0) + 13, '0', 9, '#333')
         + label(120, 146, '20年をこえると、1年あたりの控除が大きくなる', 9, '#b0301a'))
add('taishoku', '所得税', '退職所得控除', '20年まで40万円・こえたら70万円',
    '長く勤めた人ほど、税金がかからない「器」が大きくなります。20年をこえると、器が大きくなる速さが上がります。',
    '控除額：20年以下は40万円×勤続年数（最低80万円）、20年超は800万円＋70万円×（勤続年数−20年）。退職所得＝（収入−退職所得控除額）×1/2。例：勤続30年なら控除1,500万円。',
    body, '所得税法 第30条・国税庁 No.1420（docs/FACTS.md 362・363行）')

# 8 相続税の基礎控除：3,000万円＋600万円×法定相続人の数（FACTS 607行）
body = label(120, 14, '相続税の基礎控除（税金がかからない枠）', 10, '#1d3d6b')
base = 112; k = 0.016
for i, n in enumerate((1, 2, 3)):
    x = 30 + i * 66
    h1 = 3000 * k; h2 = 600 * n * k
    body += f'<rect x="{x}" y="{base - h1:.1f}" width="44" height="{h1:.1f}" fill="#9ac48a" stroke="#fff" stroke-width="1"/>'
    body += f'<rect x="{x}" y="{base - h1 - h2:.1f}" width="44" height="{h2:.1f}" fill="#f2a33a" stroke="#fff" stroke-width="1"/>'
    body += label(x + 22, base - h1 - h2 - 5, f'{3000 + 600 * n:,}万円', 9.5, '#b0301a') + label(x + 22, base + 13, f'相続人 {n}人', 9, '#333', 'middle', False)
    body += label(x + 22, base - h1 / 2 + 4, '3,000', 8.5, '#1f4a14')
body += f'<line x1="20" y1="{base}" x2="226" y2="{base}" stroke="#3a3a48" stroke-width="1.2"/>'
body += label(120, 142, '相続人が1人ふえるごとに600万円ふえる', 9.5, '#1d3d6b')
add('kisokoujo', '相続税', '相続税の基礎控除', '3,000万円＋600万円×人数',
    '家族の人数に合わせて大きくなる「非課税の器」です。どの家にも3,000万円の土台があり、相続人が1人ふえるごとに600万円ずつ器が大きくなります。',
    '遺産に係る基礎控除額＝3,000万円＋600万円×法定相続人の数。法定相続人の数は、相続を放棄した人がいても放棄がなかったものとして数える。養子は実子がいれば1人、いなければ2人まで。',
    body, '相続税法 第15条・国税庁（docs/FACTS.md 607行）')

# 9 損益通算できる4つの所得（FACTS 376行）
def chip(x, y, w, t, ok):
    col, bd = ('#f6c9a8', '#b0301a') if ok else ('#e6e8ec', '#9aa0aa')
    return f'<rect x="{x}" y="{y}" width="{w}" height="20" rx="4" fill="{col}" stroke="{bd}" stroke-width="1.2"/>' + label(x + w / 2, y + 14, t, 9.5, '#222' if ok else '#777', 'middle', ok)
body = label(120, 14, '赤字を、ほかの所得と差し引きできる？', 10, '#1d3d6b')
body += label(10, 34, 'できる（4つ）', 9.5, '#b0301a', 'start')
for i, t in enumerate(('不動産', '事業', '山林', '譲渡')):
    body += chip(10 + i * 56, 40, 50, t, True)
body += label(120, 76, '「ふ・じ・さん・じょう」', 12, '#b0301a')
body += label(10, 96, 'できない', 9.5, '#666', 'start')
for i, t in enumerate(('配当', '給与', '一時', '雑')):
    body += chip(10 + i * 56, 102, 50, t, False)
body += label(120, 142, '利子・退職は、そもそも赤字が出ない', 9, '#555', 'middle', False)
add('tsuusan', '所得税', '損益通算できる所得', '不動産・事業・山林・譲渡',
    '家計簿で、ある財布の赤字をほかの財布の黒字で埋め合わせるようなものです。ただし埋め合わせに使える財布は4つだけで、合い言葉は「ふ・じ・さん・じょう」です。',
    '損益通算できるのは不動産所得・事業所得・山林所得・譲渡所得の損失。配当・給与・一時・雑所得の損失は通算できない（利子・退職所得は損失が生じない）。生活に通常必要でない資産などの損失には例外がある。',
    body, '国税庁 タックスアンサー No.2250（docs/FACTS.md 376行）')

# 10 NISA（2024年から）の2つの枠（FACTS 313行）
body = label(120, 14, 'NISA（2024年から）の2つの枠', 10.5, '#1d3d6b')
k = 0.22; base = 92
for x, amt, t, col in ((40, 120, 'つみたて投資枠', '#9ac48a'), (140, 240, '成長投資枠', '#7aa6d6')):
    h = amt * k
    body += f'<rect x="{x}" y="{base - h:.1f}" width="60" height="{h:.1f}" fill="{col}" stroke="#2a4a7a" stroke-width="1"/>' + label(x + 30, base - h - 5, f'年{amt}万円', 10, '#b0301a') + label(x + 30, base + 13, t, 9, '#222')
body += label(120, 70, '＋', 16, '#555') + f'<line x1="24" y1="{base}" x2="216" y2="{base}" stroke="#3a3a48" stroke-width="1.2"/>'
body += label(120, 124, '非課税で持てる上限 1,800万円', 10.5, '#b0301a')
body += label(120, 140, '（うち成長投資枠は1,200万円まで）・期間は無期限', 9, '#333', 'middle', False)
add('nisa', '金融資産', 'NISAの2つの枠', '年120万円＋年240万円',
    '2つの貯金箱を同時に使えるイメージです。毎月コツコツ用のつみたて投資枠と、まとめて買える成長投資枠があり、両方あわせて1,800万円まで、非課税のまま持っておけます。',
    'つみたて投資枠 年120万円、成長投資枠 年240万円（併用可）。非課税保有限度額は1,800万円（うち成長投資枠1,200万円、簿価残高方式）。非課税保有期間は無期限。',
    body, '金融庁 NISA特設ウェブサイトほか（docs/FACTS.md 313行）')

# 11 一時所得の計算（満期保険金の例、FACTS 237行）
k = 0.12; base = 104
body = label(120, 14, '一時所得の計算（満期保険金の例）', 10.5, '#1d3d6b')
steps = [(600, 0, '受取額', '#3b6aa8', '600'), (500, 0, '保険料', '#9aa0aa', '−500'), (50, 0, '控除', '#c9a227', '−50'), (50, 0, '残り', '#7aa6d6', '50'), (25, 0, '×1/2', '#b0301a', '25')]
for i, (v, _, t, col, num) in enumerate(steps):
    x = 12 + i * 44; h = v * k
    body += f'<rect x="{x}" y="{base - h:.1f}" width="36" height="{h:.1f}" fill="{col}" stroke="#fff" stroke-width="1"/>' + label(x + 18, base - h - 4, num, 9.5, '#222') + label(x + 18, base + 12, t, 8.5, '#333', 'middle', False)
body += f'<line x1="8" y1="{base}" x2="232" y2="{base}" stroke="#3a3a48" stroke-width="1.2"/>'
body += label(120, 130, '（収入−支出−50万円）× 1/2', 10.5, '#1d3d6b')
body += label(120, 146, '（600−500−50）× 1/2 ＝ 25万円が課税の対象', 9, '#b0301a')
add('ichiji', '所得税', '一時所得の計算', '（収入−支出−50万円）×1/2',
    'もらったお金から、そのために払ったお金と特別控除の50万円を引き、残りの半分だけに税金がかかる、という順番で考えます。',
    '一時所得＝総収入金額−その収入を得るために支出した金額−特別控除額（最高50万円）。総所得金額に入れるのはその2分の1。例：満期保険金600万円・払込保険料500万円→（600−500−50）×1/2＝25万円。',
    body, '所得税法 第34条（docs/FACTS.md 237行）')

# 12 傷病手当金（健康保険法 第99条、協会けんぽ、FACTS 36行）
body = label(120, 16, '傷病手当金のもらい方', 10.5, '#1d3d6b')
for i in range(7):
    x = 12 + i * 31; wait = i < 3
    body += f'<rect x="{x}" y="32" width="27" height="30" rx="4" fill="{"#c9d2de" if wait else "#5a9a4a"}" stroke="#3a3a48"/>' + label(x + 13.5, 52, f'{i + 1}日', 9.5, '#333' if wait else '#fff')
body += '<path d="M12 70 h89" stroke="#7a8aa8" stroke-width="2"/>' + label(56, 84, '連続3日休む（待期）', 9, '#555')
body += '<path d="M105 70 h118" stroke="#5a9a4a" stroke-width="2"/><path d="M223 70 l-6 -4 v8z" fill="#5a9a4a"/>' + label(164, 84, '4日目から支給', 10, '#2f6a28')
body += '<rect x="14" y="96" width="212" height="44" rx="5" fill="#fff" stroke="#3b6aa8"/>'
body += label(120, 113, '1日あたり 標準報酬月額の平均÷30×3分の2', 9.5, '#1d3d6b')
body += label(120, 131, '通算1年6か月まで', 10.5, '#b0301a')
add('shoubyou', '年金と保険', '傷病手当金', '4日目から3分の2',
    'カレンダーで数えると、休みはじめの3日間は「待期」。4日目の欄から、手当がもらえる日になります。',
    '業務外の病気やけがで仕事ができず、連続3日休んだ（待期）あと、4日目から支給。1日あたり、標準報酬月額の平均÷30×3分の2。支給は通算1年6か月まで。',
    body, '健康保険法 第99条、全国健康保険協会「病気やケガで会社を休んだとき」（docs/FACTS.md 36行）')

out = pathlib.Path(__file__).resolve().parent.parent / 'data' / 'pics.json'
out.write_text(json.dumps(PICS, ensure_ascii=False, indent=1) + '\n')
print('wrote', len(PICS), 'pics ->', out)
