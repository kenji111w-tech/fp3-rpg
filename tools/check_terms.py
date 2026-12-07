# 用語チェック：会話（授業）の中で、用語が説明される前に使われていないかを調べる
import json, sys
w = json.load(open('data/world.json'))
import sys as _s, os as _o; _s.path.insert(0, 'tools'); import tk_content as _C; TOWNS = _C.ORDER
keys = sorted(w['stages'], key=lambda s: (TOWNS.index(s.split('-')[0]), 9 if s.endswith('boss') else int(s.split('-')[1])))
# 用語 → その意味を説明するステージ（そこより前に出てきたら警告）
DEF = {
 '被保険者': 'A1-2',
 '標準報酬月額': 'A1-2',
 '可処分所得': 'A2-1',
 '受給資格期間': 'A2-3',
}
bad = 0
for term, dk in DEF.items():
    di = keys.index(dk)
    for k in keys[:di]:
        for L in (w['stages'][k].get('lesson') or []):
            t = L[1] if isinstance(L, list) else L
            if term in t:
                print(f'説明前に使用：「{term}」 {k}（説明は{dk}）: {t[:60]}'); bad += 1
    # 説明するステージに用語が本当に出てくるか
    if not any(term in (L[1] if isinstance(L, list) else L) for L in (w['stages'][dk].get('lesson') or [])):
        print(f'説明ステージに用語がない：「{term}」 {dk}'); bad += 1
print('用語の先出し：', bad)
sys.exit(1 if bad else 0)
