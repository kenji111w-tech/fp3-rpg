# FP3級RPG の物語の骨組み（先生・仲間・ボスのあと・技・試験の説明）
# 舞台：こもれび市の「こもれび相談所」（くらしとお金の相談所）。悪役は、まちの人のお金をねらう《カネクイ商会》。
G = 'トキ'
MATE = {  # 町ごとにいっしょに歩く仲間
    'A1': 'haru', 'A2': 'haru', 'B1': 'haru', 'B2': 'haru',
    'C1': 'yui', 'C2': 'yui', 'D1': 'souta', 'D2': 'souta',
    'E1': 'yoshie', 'E2': 'yoshie', 'F1': 'yoshie', 'F2': 'yoshie',
}
NAME = dict(hero='主人公', haru='ハル', yui='ユイ', souta='ソウタ', yoshie='ヨシエ')
JOIN = {
    'A1': [['？？？', 'あの、こもれび相談所の新人さんですよね？ わたしはハル。市役所の「くらしの保険と年金」の窓口で働いています。'],
           ['ハル', 'カネクイ商会が来てから、使える制度を知らないまま損をする人が増えているんです。《社会保険》を知っていれば防げたのに。'],
           ['ハル', 'いっしょに町の人を助けましょう。まずはFPの仕事のルール、それから《健康保険》などの社会保険からですね。'], 'ハルが仲間に加わった！'],
    'C1': [['？？？', 'はじめまして、{n}さん。こもれび信用金庫で資産運用の相談を受けている、ユイです。'],
           ['ユイ', 'カネクイ商会は「必ずもうかる」と言って、あやしい商品を売っているの。《金融資産運用》の知識で見ぬきましょう。'],
           ['ハル', '{n}さん、わたしは窓口にもどって、年金の相談会の準備をしますね。お金の運用はユイさんがくわしいですよ。'],
           'ハルがパーティーをはなれた。', 'ユイが仲間に加わった！'],
    'D1': [['？？？', 'やあ、{n}さん。駅前の税理士事務所で働いている、ソウタです。'],
           ['ソウタ', 'カネクイ商会は、税金のしくみを知らない人に、損な申告をさせているらしい。《タックスプランニング》で止めよう。'],
           ['ユイ', '{n}さん、わたしは信用金庫で被害の相談を受けておくね。税金のことはソウタさんにまかせますよ。'],
           'ユイがパーティーをはなれた。', 'ソウタが仲間に加わった！'],
    'E1': [['？？？', 'まあまあ、あなたが{n}さんね。司法書士のヨシエよ。登記と相続の手続きなら、まかせてちょうだい。'],
           ['ヨシエ', 'カネクイ商会は、お年寄りの土地や家、そして相続までねらっているの。《不動産》と《相続》の知識で守りましょう。'],
           ['ソウタ', 'じゃあ、ぼくは事務所で申告のやり直しを手伝っておくよ。ここからは土地と相続だね。たのんだよ。'],
           'ソウタがパーティーをはなれた。', 'ヨシエが仲間に加わった！'],
}
# 技：町ごとに主人公の技1つ＋仲間の技1つ（kids は SKIDS。技の名前どおりの知識。主人公の技はステージ1、仲間の技はステージ3までに習う知識）
SK = {
    'A1': ('kagami', 'まことの鏡', 'identify', 'kenpo', '健康保険', 'heal'),
    'A2': ('keisu', '6つの係数', 'hit', 'nenkin', '年金の盾', 'guard'),
    'B1': ('seiho', 'クーリング・オフ', 'hit', 'shoken', '保険証券', 'identify'),
    'B2': ('sonpo', '損害保険', 'hit', 'daisan', '第三分野', 'heal'),
    'C1': ('keiki', '景気の物さし', 'hit', 'saiken', '債券の利回り', 'identify'),
    'C2': ('toshin', '投資信託', 'hit', 'nisa', 'NISA', 'guard'),
    'D1': ('shotoku', '累進税率', 'hit', 'tsusan', '退職所得控除', 'identify'),
    'D2': ('kojo', '損益通算', 'hit', 'zeigaku', '所得控除', 'heal'),
    'E1': ('toki', '登記の盾', 'guard', 'kenpei', '建ぺい率', 'hit'),
    'E2': ('fudozei', '不動産の税', 'hit', 'katsuyo', '有効活用', 'heal'),
    'F1': ('zoyo', '贈与税', 'hit', 'sozokunin', '相続人', 'identify'),
    'F2': ('sozokuzei', '相続税', 'hit', 'hyoka', '財産評価', 'guard'),
}
# 技と結びつく知識（町ファイルを書いた人が、その町の knowledge_id から2つずつ選んで入れる。ない技は自動で選ぶ）
SKIDS = {
    'kagami': ['A1-ETHIC-TAX', 'A1-ETHIC-INS'], 'kenpo': ['A1-KENPO-KOGAKU', 'A1-KENPO-SHOBYO'],
    'keisu': ['A2-KEISU-SHIHON', 'A2-KEISU-GENSAI'], 'nenkin': ['A2-NENKIN-KISO10', 'A2-NENKIN-KURISAGE'],
    'seiho': ['B1-COOL-KIKAN', 'B1-HOGO-SEIHO'], 'shoken': ['B1-SHURUI-YORO', 'B1-HENGAKU'],
    'sonpo': ['B2-ICHIBU', 'B2-JISHIN-WARIAI'], 'daisan': ['B2-GAN', 'B2-SENSHIN'],
    'keiki': ['C1-KEIKI-SENKO', 'C1-KEIKI-CHIKO'], 'saiken': ['C1-RIMAWARI-SAISHU', 'C1-KAKUZUKE'],
    'toshin': ['C2-TOSHIN-SHINTAKU', 'C2-TOSHIN-INDEX'], 'nisa': ['C2-NISA-WAKU', 'C2-NISA-SHOGAI'],
    'shotoku': ['D1-RUISHIN', 'D1-SOGO'], 'tsusan': ['D1-TAISHOKU-KOJO', 'D1-TAISHOKU-HALF'],
    'kojo': ['D2-TSUSAN-4', 'D2-TSUSAN-TOCHI'], 'zeigaku': ['D2-FUYO-TOKUTEI', 'D2-IRYO-KEISAN'],
    'toki': ['E1-TOKI-KOSHIN', 'E1-TOKI-KENRI'], 'kenpei': ['E1-KENPEI-KEISAN', 'E1-YOSEKI-DORO'],
    'fudozei': ['E2-SHUTOKU-ZEIRITSU', 'E2-SHUTOKU-KOJO'], 'katsuyo': ['E2-KATSUYO-TOKAKOKAN', 'E2-RIMAWARI-NOI'],
    'zoyo': ['F1-ZOYO-KISO', 'F1-ZOYO-SOKUSAN'], 'sozokunin': ['F1-SOZOKU-JUNI', 'F1-SOZOKUBUN'],
    'sozokuzei': ['F2-HIKAZEI-500', 'F2-SAIMU-SOSHIKI'], 'hyoka': ['F2-ROSENKA', 'F2-SHOKIBO-KYOJU'],
}


def world(TOWNS, ORDER, ENEMIES, Q=None):
    import tk_content as C
    Q = C.Q
    kids = lambda t, st: list(dict.fromkeys(q['knowledge_id'] for q in Q if q['town'] == t and q['stage'] == st and q['pool'] == 'practice' and q['topic'] != 'identify'))
    skills = {}
    for t in ORDER:
        a, an, at, b, bn, bt = SK[t]; mate = MATE[t]
        for sid, nm, typ, user, st in [(a, an, at, 'hero', 1), (b, bn, bt, mate, 3)]:
            k = SKIDS.get(sid) or kids(t, st)[:2] or kids(t, 1)[:2]
            allk = {}
            for q in Q:
                if q['pool'] == 'practice' and q['topic'] != 'identify': allk[q['knowledge_id']] = min(allk.get(q['knowledge_id'], 9), q['stage'])
            assert all(x in allk and allk[x] <= st for x in k), (sid, k)  # 技を覚える前に習う知識だけ
            pre = t[0]
            eff = dict(identify=dict(type='identify'), guard=dict(type='guard'),
                       heal=dict(type='heal', rate=.15, mult=2 if user != 'hero' else 1.5, text=f'「{nm}」で体勢を立て直し、弱点を突いた！'),
                       hit=dict(type='hit', on=pre, mult=2.5, base=1.5, text=f'「{nm}」で弱点を突いた！'))[typ]
            desc = dict(identify='敵の正体と弱点を見抜く。見抜いた敵は再生しなくなり、受けるダメージが1.5倍になる。',
                        guard='予告中に使うと、たいさくを誤っても大技のダメージが半分になる。',
                        heal='味方全員のHPを15%回復し、敵に強い攻撃をする。',
                        hit=f'弱点を突く強い攻撃（{C.SUBJ[pre]}の魔物には2.5倍、それ以外は1.5倍）。')[typ]
            skills[sid] = dict(name=nm, user=user, mp=2 if typ in ('identify', 'guard') else 3, kids=k, desc=desc, effect=eff)
    joins = {}
    for t, lines in JOIN.items():
        if t in TOWNS:
            j = dict(member=MATE[t], party=['hero', MATE[t]], lines=lines)
            if t != C.ORDER[0]: j.update(key=MATE[t] + t, catchUp=2)
            joins['hq' if t == C.ORDER[0] else 't' + t] = j
    bossAfter = {}
    for i, t in enumerate(ORDER):
        L = list(TOWNS[t]['boss_after'])
        bossAfter[t + '-boss'] = dict(flags=[t.lower() + 'clear'], lines=L)
        if i == len(ORDER) - 1:
            bossAfter[t + '-boss'].update(cleared=True, clearReport=True, back=dict(map='hq', x=8, y=8), roll=[
                '――おめでとう！ 「こもれび相談所」の物語は、これで完結です。――',
                '主人公：{n}（Lv{lv}）\n仲間：ハル（市役所の保険と年金の窓口）・ユイ（信用金庫）・ソウタ（税理士事務所）・ヨシエ（司法書士）\n先生：トキ（こもれび相談所の所長）',
                '学んだ知識 {learned}こ／習得 {mastered}こ\n判断・解答 {answers}回（正しい {rate}%）\n学習時間 {time}',
                'カネクイ商会は去り、こもれび市のくらしとお金は、まちの人たちの手にもどった。\nこもれび相談所の灯りは、今日も商店街のはずれにともっている。',
                'この旅で身につけた知恵が、本物の試験と、まちの人のくらしを守る力になりますように。',
                '――おわり――',
            ], after=['（エンディングのあとも、続けられます。いまの記録を残しました）', ['トキ', '{n}、よくやったね。仕上げは《試験センター》の模試だよ。本番と同じ60問・90分で、合格の目安を確かめておいで。']])
    base = dict(
        hero=dict(id='hero', name='ユウ', lv=1, hp=30, mhp=30, mp=8, mmp=8, atk=9, **{'def': 4}),
        haru=dict(id='haru', name='ハル', lv=1, hp=26, mhp=26, mp=10, mmp=10, atk=7, bonusPrefix='AB', **{'def': 5}),
        yui=dict(id='yui', name='ユイ', lv=10, hp=72, mhp=72, mp=28, mmp=28, atk=17, bonusPrefix='C', **{'def': 13}),
        souta=dict(id='souta', name='ソウタ', lv=16, hp=104, mhp=104, mp=40, mmp=40, atk=23, bonusPrefix='D', **{'def': 17}),
        yoshie=dict(id='yoshie', name='ヨシエ', lv=22, hp=118, mhp=118, mp=46, mmp=46, atk=26, bonusPrefix='EF', **{'def': 19}),
    )
    tut = ['nemuke']
    story = dict(
        opening=[
            '――春。こもれび市の商店街のはずれにある、小さな「こもれび相談所」。くらしとお金の相談を、むかしから受けてきた場所だ。',
            '{n}は、この相談所の新人として働きはじめた。持っているのは、FP（ファイナンシャル・プランナー）をめざす気持ちだけ。',
            ['トキ', '（奥の机から）おや、来たね、{n}。わたしは所長のトキ。むかしはFPとして、この町の家計の相談をたくさん受けてきたんだよ。'],
            ['トキ', 'でも最近、《カネクイ商会》が来てから、使える制度を知らないまま損をしたり、だまされたりする人が増えていてね。'],
            ['トキ', 'まずは相談所に入っておいで。左上の建物だよ。'],
        ],
        mentor=dict(
            name=G, tutorialEnemy=tut[0] if tut else None,
            notYet='（先に、こもれび相談所のトキさんに会おう。相談所は、地区の左上の建物だ）',
            intro=[
                [G, '来たね、{n}。FPは、お客さんの夢や心配ごとを聞いて、お金の面から暮らしの計画を手伝う仕事だよ。'],
                [G, 'あんたがめざす《3級FP技能検定》の話をしよう。試験の分野は6つだよ。'],
                [G, 'まず《ライフプランニングと資金計画》と《リスク管理》。'],
                [G, '次に《金融資産運用》と《タックスプランニング》。'],
                [G, '最後に《不動産》と《相続・事業承継》だね。'],
                [G, 'ここで学ぶのは、知識を問う《学科》の試験だよ。'],
                [G, '学科は《60問》を《90分》で解く。'],
                [G, '60問のうち《30問》は、文が正しいか正しくないかを答える《○×式》。'],
                [G, 'のこりの《30問》は、3つの答えから1つを選ぶ《三答択一式（さんとうたくいつしき）》だよ。'],
                [G, '1問1点で《60点》満点。《36点》（6割）以上で合格だ。'],
                [G, '試験は、パソコンの画面で答える《CBT（シービーティー）》方式だよ。'],
                [G, 'それから、これを持っていきなさい。わたしの《まことの鏡》だよ。のぞくと、お金の悪だくみが魔物の姿で見える。'],
                [G, 'ほら、相談所の中にも1匹いるよ。正しい知識で答えれば、魔物は消える。やってごらん！'],
            ],
            lose=[[G, '最初はそんなものさ。休んで、もう一度おいで。']],
            after=[
                [G, 'よし。それが、この鏡の使い方だよ。'],
                [G, '「やくそう」を3つ持っていきなさい。まずは、この商店街の困りごとからだ。最初に《公民館》で話を聞いて、それから現場を順に回っておいで。'],
                [G, '記録（セーブ）は、各地区の《公民館》で「記録」をすると残るよ。ボスに挑む前には、必ず記録しておきなさい。（記録をつけたほうがよい時は、窓口の上に💬が出る）'],
                [G, '問題を解いた「学びの記録」は自動で残る。覚えたことは消えないから、安心しなさい。'],
                '{n}はやくそうを3つ受け取った。',
            ],
            idle=['あせらなくていいよ。ひとつずつね。年金・保険・運用・税金・不動産・相続。順番に身につけなさい。', '知識は使わないとさびる。さびたら、思い出せばいいのさ。'],
            clearedMenu=None,
        ),
        joins=joins, bossAfter=bossAfter, wildDefault=tut,
        examNote='本番・練習・弱点',
        examRule='本番（学科）は、6分野から10問ずつ、○×式30問と三答択一式30問の60問を90分で解きます。1問1点で、60点満点の36点（6割）以上が合格です。',
        subjects=[C.SUBJ[k] for k in 'ABCDEF'],
        roadmap=[['導入', 2], ['ライフプランニング', 14], ['リスク管理', 12], ['金融資産運用', 12], ['タックスプランニング', 14], ['不動産', 10], ['相続・事業承継', 10], ['模擬試験', 6]],
    )
    return dict(base=base, memberNames=NAME, subjectByPrefix={k: v for k, v in C.SUBJ.items()}, chapterOf=dict(A=1, B=1, C=2, D=3, E=4, F=4),
                skills=skills, story=story,
                items={'yakusou': dict(name='やくそう', price=8, desc='味方1人のHPを最大HPの3割（15以上）回復'),
                       'mizu': dict(name='まほうのみず', price=15, desc='味方1人のMPを5回復'),
                       'jouyaku': dict(name='上やくそう', price=60, desc='味方1人のHPを最大HPの7割（40以上）回復（知恵の釜でも作れる）'),
                       'keshi': dict(name='けしけし草', price=0, desc='問題に答える時に使うと、まちがいの選択肢を1つ消す。ヒントを使ったあつかいになる（知恵の釜で作る）')},
                recipes={'keshi': dict(need=[['yakusou', 2]]), 'jouyaku': dict(need=[['yakusou', 2], ['mizu', 1]])})
