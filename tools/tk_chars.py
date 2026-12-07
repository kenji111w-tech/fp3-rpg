# 仲間（data/characters.json）、合言葉（data/aikotoba.json）、出題範囲表（data/syllabus.json）を作る
import json, os
import tk_content as C
H = os.path.dirname(os.path.abspath(__file__)); D = os.path.join(H, '..', 'data')
TOWNS, STAGES, ENEMIES, Q = C.load()
CH = dict(
    members=dict(
        haru=dict(name='ハル', role='ライフプラン・リスク管理の案内役（市役所の保険と年金の窓口）', subject='ライフプランニングと資金計画', kuchiguse='使える制度は、知っている人だけが使えるんです。',
                  tips=['健康保険・介護保険・雇用保険・労災保険は、だれが入り、だれが払うかで整理しましょう。', '年金は「何歳から」「何年分」「いくら」の3つをセットで覚えますよ。', '保険は「死亡」「病気・けが」「もの・責任」のどれに備えるかで分けましょう。']),
        yui=dict(name='ユイ', role='金融資産運用の案内役（信用金庫の運用相談）', subject='金融資産運用', kuchiguse='「必ずもうかる」は、必ずあやしいの。',
                 tips=['金利が上がると、債券の値段は下がる。シーソーで覚えてね。', 'PER・PBR・ROE・配当利回りは、何で割るかを覚えると迷わないよ。', '預金保険は1人1金融機関あたり元本1,000万円とその利息まで。']),
        souta=dict(name='ソウタ', role='タックスプランニングの案内役（税理士事務所）', subject='タックスプランニング', kuchiguse='税金は、手順どおりに計算すれば、こわくないよ。',
                   tips=['所得は10種類。どの所得かを決めてから計算しよう。', '損益通算できるのは、不動産・事業・山林・譲渡の4つの損失だけ（例外あり）。', '所得控除は所得から、税額控除は税額から引く。']),
        yoshie=dict(name='ヨシエ', role='不動産・相続の案内役（司法書士）', subject='不動産', kuchiguse='土地も家も、だれのものかをはっきりさせるのが一番よ。',
                    tips=['相続分は、配偶者と子なら2分の1ずつ。配偶者と親なら3分の2と3分の1。', '基礎控除は「3,000万円＋600万円×法定相続人の数」。', '建ぺい率と容積率は、どちらの割合かを取りちがえないで。']),
        roshi=dict(name='トキ', role='先生（こもれび相談所の所長・元FP）', subject='', kuchiguse='お金の話は、くらしの話なんだよ。',
                   tips=['問題は最後まで読みなさい。「適切」か「不適切」かを取りちがえないようにね。', '「必ず」「すべて」は疑いなさい。', '学科は60問中36問で合格。あわてず6割を取りにいこう。']),
    ),
    subjectMember={'ライフプランニングと資金計画': 'haru', 'リスク管理': 'haru', '金融資産運用': 'yui', 'タックスプランニング': 'souta', '不動産': 'yoshie', '相続・事業承継': 'yoshie'},
    boss={},
)
json.dump(CH, open(os.path.join(D, 'characters.json'), 'w'), ensure_ascii=False, indent=1)

AK = dict(tips=[
    dict(id='AK001', town='V0', topic='*', word='「すべて」「必ず」「いかなる場合も」「決して」', ans='言い切る言葉がある選択肢は、誤りのことが多い。例外が1つでもあれば誤りになる。'),
    dict(id='AK002', town='V0', topic='*', word='三答択一の「（　　）にあてはまる語句」', ans='空欄の前後をよく読み、単位（％・年・円）がそろう選択肢をしぼってから選ぶ。'),
    dict(id='AK003', town='V0', topic='*', word='○×問題の「適切」「不適切」', ans='文の中の数字・期間・だれが・いつを1つずつ確かめる。1か所でもちがえば「不適切」。'),
] + C.AIKO_L)
json.dump(AK, open(os.path.join(D, 'aikotoba.json'), 'w'), ensure_ascii=False, indent=1)

SY = dict(items=[])
n = {}
for t in C.ORDER:
    if t not in TOWNS: continue
    topics = {}
    for q in Q:
        if q['town'] == t and q['pool'] in ('practice', 'mock') and q['topic'] not in ('identify', '試験のしくみ'):
            topics.setdefault(q['topic'], set()).add(q['knowledge_id'])
    for tp, kids in topics.items():
        k = t[0]; n[k] = n.get(k, 0) + 1
        SY['items'].append(dict(id=f'{k}-{n[k]:02d}', subject=C.SUBJ[k], area=TOWNS[t]['name'], item=tp, kid_prefixes=sorted(kids)))
json.dump(SY, open(os.path.join(D, 'syllabus.json'), 'w'), ensure_ascii=False, indent=1)
print('chars ok', len(AK['tips']), 'tips', len(SY['items']), 'syllabus items')
