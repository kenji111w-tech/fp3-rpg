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

out = pathlib.Path(__file__).resolve().parent.parent / 'data' / 'pics.json'
out.write_text(json.dumps(PICS, ensure_ascii=False, indent=1) + '\n')
print('wrote', len(PICS), 'pics ->', out)
