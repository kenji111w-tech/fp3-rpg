# FP3級RPGの中身（町・ステージ・魔物・問題）を、町ごとのファイル tools/tt_*.py から集める。
# 町ファイルは下の関数（TOWN / STAGE / ENEMY / m5 / sit / ident / mock / AIKO）だけを呼ぶ。
import os, glob, json
H = os.path.dirname(os.path.abspath(__file__))
DV = '2026.12.08-proto'
TOWNS, STAGES, ENEMIES, Q, AIKO_L = {}, {}, {}, [], []
ORDER = ['A1', 'A2', 'B1', 'B2', 'C1', 'C2', 'D1', 'D2', 'E1', 'E2', 'F1', 'F2']
SUBJ = dict(A='ライフプランニングと資金計画', B='リスク管理', C='金融資産運用', D='タックスプランニング', E='不動産', F='相続・事業承継', V='導入', J='実技（資産設計提案業務）')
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
    # --- A1（FPと関連法規・社会保険）で確認したページ ---
    'ZEIRISHI': ('国税庁 税理士制度Q&A（税理士でない者の税理士業務）', 'https://www.nta.go.jp/taxes/zeirishi/zeirishiseido/qa/06.htm'),
    'BENGO': ('弁護士法（e-Gov法令検索）', EG('324AC1000000205')),
    'TOSHIJOGEN': ('関東財務局 登録に係るQ&A（投資助言・代理業）', 'https://lfb.mof.go.jp/kantou/rizai/pagekthp0320003150.html'),
    'RINRI': ('日本FP協会 会員倫理規程', 'https://www.jafp.or.jp/about_jafp/outline/regulations/files/rinri_kitei.pdf'),
    'K_KOGAKU': ('協会けんぽ 高額療養費の自己負担限度額', 'https://www.kyoukaikenpo.or.jp/benefit/high_cost_medical_expenses/002/'),
    'K_SHOBYO': ('協会けんぽ 傷病手当金', 'https://www.kyoukaikenpo.or.jp/benefit/injury_and_sickness_allowance/index.html'),
    'K_ICHIJI': ('協会けんぽ 出産育児一時金', 'https://www.kyoukaikenpo.or.jp/benefit/childbirth/002/index.html'),
    'K_TEATE': ('協会けんぽ 出産手当金', 'https://www.kyoukaikenpo.or.jp/benefit/childbirth/001/index.html'),
    'K_NINI': ('協会けんぽ 任意継続', 'https://www.kyoukaikenpo.or.jp/benefit/voluntary_continuation/index.html'),
    'M_FUTAN': ('厚生労働省 資料（医療費の窓口負担割合）', 'https://www.mhlw.go.jp/content/000937919.pdf'),
    'M_KAIGO': ('厚生労働省 介護保険制度の概要（令和7年7月）', 'https://www.mhlw.go.jp/content/001512842.pdf'),
    'HW_KIHON': ('ハローワーク 基本手当について', 'https://www.hellowork.mhlw.go.jp/insurance/insurance_basicbenefit.html'),
    'HW_QA': ('ハローワーク よくあるご質問（基本手当）', 'https://www.hellowork.mhlw.go.jp/help/question05.html'),
    'HW_KOREI': ('ハローワーク 高年齢雇用継続給付', 'https://www.hellowork.mhlw.go.jp/insurance/insurance_continue.html'),
    'M_KOREI': ('厚生労働省 高年齢雇用継続給付の支給率の変更（令和7年4月1日）', 'https://www.mhlw.go.jp/stf/seisakunitsuite/bunya/0000160564_00043.html'),
    'M_IKUJI': ('厚生労働省 母性健康管理 用語辞典（育児休業給付金）', 'https://www.bosei-navi.mhlw.go.jp/glossary/provide06.html'),
    'M_KYOIKU': ('厚生労働省 一般教育訓練給付金Q&A', 'https://www.mhlw.go.jp/stf/seisakunitsuite/bunya/0000197028.html'),
    'R_KYUGYO': ('福井労働局 休業（補償）等給付', 'https://jsite.mhlw.go.jp/fukui-roudoukyoku/hourei_seido_tetsuzuki/rousai_hoken/hourei_seido/kyugyou.html'),
    'R_HOKENRYO': ('厚生労働省 労働保険料の申告・納付', 'https://www.mhlw.go.jp/www2/topics/seido/daijin/hoken/980916_3.htm'),
    'R_TAISHO': ('岩手労働局 資料（労災保険・雇用保険の対象者）', 'https://jsite.mhlw.go.jp/iwate-roudoukyoku/content/contents/002898318.pdf'),
    # --- A2（ライフプラン・教育資金・住宅ローン・年金）で確認したページ ---
    'CF': ('J-FLEC 連携講座資料「ライフプランを描く②」（日本FP協会）', 'https://j-flec.go.jp/wpimages/uploads/collaborative-courses_06_202606.pdf'),
    'KEISU': ('3級FP 試験範囲「ライフプランニングの考え方・手法」（係数は複利の式で計算して確認）', 'https://www.jafp.or.jp/exam/'),
    'JFC': ('日本政策金融公庫 国の教育ローン まるわかり本', 'https://www.jfc.go.jp/n/finance/ippan/pdf/kyouiku_maruwakari.pdf'),
    'JASSO': ('日本学生支援機構 第一種奨学金', 'https://www.jasso.go.jp/shogakukin/about/taiyo/taiyo_1shu/index.html'),
    'ZENGIN': ('全国銀行協会 住宅ローンの仕組みと返済方法', 'https://www.zenginkyo.or.jp/article/tag-d/5215/'),
    'FLAT35': ('住宅金融支援機構 【フラット35】資料（2026年4月現在）', 'https://www.flat35.com/files/topics/6167_ext_99_1.pdf'),
    'N_SEIDO': ('日本年金機構 公的年金制度の種類と加入する制度', 'https://www.nenkin.go.jp/service/seidozenpan/20140710.html'),
    'N_MENJO': ('日本年金機構 国民年金保険料の免除・猶予（パンフレット）', 'https://www.nenkin.go.jp/service/pamphlet/kokuminnenkin.files/2.pdf'),
    'N_HOKENRYO': ('日本年金機構 国民年金保険料', 'https://www.nenkin.go.jp/service/kokunen/hokenryo/hokenryo.html'),
    'N_KOSEIHR': ('日本年金機構 厚生年金保険の保険料', 'https://www.nenkin.go.jp/service/kounen/hokenryo/hoshu/20150515-01.html'),
    'N_KISO': ('日本年金機構 老齢基礎年金の受給要件・年金額', 'https://www.nenkin.go.jp/service/jukyu/seido/roureinenkin/jukyu-yoken/20150401-02.html'),
    'N_KURIAGE': ('日本年金機構 年金の繰上げ受給', 'https://www.nenkin.go.jp/service/jukyu/seido/roureinenkin/kuriage-kurisage/20140421-01.html'),
    'N_KURISAGE': ('日本年金機構 年金の繰下げ受給', 'https://www.nenkin.go.jp/service/jukyu/seido/roureinenkin/kuriage-kurisage/20140421-02.html'),
    'N_ZAISHOKU': ('日本年金機構 在職老齢年金制度の改正（令和8年4月）', 'https://www.nenkin.go.jp/tokusetsu/zairoukaisei.html'),
    'N_KAKYU': ('日本年金機構 加給年金額と振替加算', 'https://www.nenkin.go.jp/service/jukyu/seido/roureinenkin/kakyu-hurikae/20150401.html'),
    'N_SHOGAI': ('日本年金機構 障害基礎年金の受給要件・年金額', 'https://www.nenkin.go.jp/service/jukyu/seido/shougainenkin/jukyu-yoken/20150514.html'),
    'M_SHOGAI': ('厚生労働省 障害年金', 'https://www.mhlw.go.jp/stf/newpage_21070.html'),
    'N_IZOKUKISO': ('日本年金機構 遺族基礎年金', 'https://www.nenkin.go.jp/service/jukyu/seido/izokunenkin/jukyu-yoken/20150401-04.html'),
    'N_IZOKUKOSEI': ('日本年金機構 遺族厚生年金', 'https://www.nenkin.go.jp/service/jukyu/seido/izokunenkin/jukyu-yoken/20150424.html'),
    'N_FUKA': ('日本年金機構 付加保険料の納付', 'https://www.nenkin.go.jp/service/kokunen/hokenryo/fukanofu.html'),
    'N_IDECO': ('日本年金機構 年金委員研修資料（iDeCo・国民年金基金、2026年）', 'https://www.nenkin.go.jp/service/riyoushabetsu/nenkiniin/kenshu/7.files/shiryou02_2026.pdf'),
    'M_IDECO': ('厚生労働省 iDeCoの概要', 'https://www.mhlw.go.jp/stf/seisakunitsuite/bunya/nenkin/kyoshutsu/ideco.html'),
    'M_DC': ('厚生労働省 確定拠出年金制度の概要', 'https://www.mhlw.go.jp/stf/seisakunitsuite/bunya/nenkin/nenkin/kyoshutsu/gaiyou.html'),
    'M_KIKIN': ('厚生労働省 国民年金基金制度', 'https://www.mhlw.go.jp/stf/seisakunitsuite/bunya/0000059350.html'),
    'SHOKIBO': ('中小機構 小規模企業共済とは', 'https://kyosai-web.smrj.go.jp/skyosai/entry/index.html'),
    # --- B1（保険の基本・生命保険）で確認したページ ---
    'F_KINSHI': ('金融庁 資料（保険業法第300条 保険募集の禁止行為）', 'https://www.fsa.go.jp/singi/singi_kinyu/hoken_teikyou/siryou/20121019/03.pdf'),
    'J_HOGO': ('生命保険文化センター Q&A（生命保険契約者保護機構）', 'https://www.jili.or.jp/knows_learns/q_a/life_insurance/life_insurance_q21.html'),
    'SP_QA1': ('損害保険契約者保護機構 Q&A1（破綻したら保険はどうなるか）', 'https://www.sonpohogo.or.jp/qa/1/qa1.html'),
    'SP_QA2': ('損害保険契約者保護機構 Q&A2（補償の対象）', 'https://www.sonpohogo.or.jp/qa/1/qa2.html'),
    'F_SHOTAN': ('金融庁 少額短期保険業者について', 'https://www.fsa.go.jp/ordinary/syougaku/index.html'),
    'J_COOLING': ('生命保険文化センター Q&A（クーリング・オフ）', 'https://www.jili.or.jp/knows_learns/q_a/life_insurance/149.html'),
    'F_ESR': ('金融庁 経済価値ベースのソルベンシー規制の概要（2026年7月）', 'https://www.fsa.go.jp/policy/economic_value-based_solvency/10.pdf'),
    'J_YOTEI': ('生命保険文化センター 相談マニュアル 第6章（保険料と配当金）', 'https://www.jili.or.jp/files/consul/consultation_manual_6.pdf'),
    'J_HAITO': ('生命保険文化センター 配当金の仕組み', 'https://www.jili.or.jp/knows_learns/basic/insurance/17.html'),
    'J_SHURUI': ('生命保険文化センター 相談マニュアル 第2章（生命保険の種類）', 'https://www.jili.or.jp/files/consul/consultation_manual_2.pdf'),
    'J_SHUNYU': ('生命保険文化センター 収入保障保険', 'https://www.jili.or.jp/knows_learns/kind/main/40.html'),
    'J_NENKIN': ('生命保険文化センター 個人年金保険', 'https://www.jili.or.jp/knows_learns/kind/main/30.html'),
    'J_LN': ('生命保険文化センター リビング・ニーズ特約', 'https://www.jili.or.jp/knows_learns/kind/special/9259.html'),
    'J_TOKUTEI': ('生命保険文化センター 特定疾病保障保険', 'https://www.jili.or.jp/knows_learns/kind/main/36.html'),
    'J_KOKUCHI': ('生命保険文化センター「生活設計とリスク管理」2026年4月改訂', 'https://www.jili.or.jp/files/school/book/2026seikatsusekkeitorisukukanri.pdf'),
    'J_SEKININ': ('生命保険文化センター Q&A（いつから保障が始まるか）', 'https://www.jili.or.jp/knows_learns/q_a/life_insurance/164.html'),
    'J_YUYO': ('生命保険文化センター 保険料の払込猶予期間と失効', 'https://www.jili.or.jp/knows_learns/basic/continuance/98.html'),
    'J_FUKKATSU': ('生命保険文化センター Q&A（失効した契約の復活）', 'https://www.jili.or.jp/knows_learns/q_a/life_insurance/158.html'),
    'J_HARAZUMI': ('生命保険文化センター 保険料の負担軽減・払込の中止と契約の継続', 'https://www.jili.or.jp/knows_learns/basic/continuance/97.html'),
    'J_KASHI': ('生命保険文化センター 相談マニュアル 第4章（自動振替貸付・契約者貸付）', 'https://www.jili.or.jp/files/consul/consultation_manual_4.pdf'),
    'HOJIN_HOKEN': ('法人税基本通達 第9章第3節 保険料等（国税庁）', 'https://www.nta.go.jp/law/tsutatsu/kihon/hojin/09/09_03.htm'),
    # --- B2（損害保険・第三分野・保険と税金）で確認したページ ---
    'S_KAGAKU': ('日本損害保険協会 損害保険Q&A 問56（保険価額と保険金額）', 'https://soudanguide.sonpo.or.jp/home/q056.html'),
    'S_SHIKKA': ('日本損害保険協会 損害保険Q&A 問52（失火責任法）', 'https://soudanguide.sonpo.or.jp/home/q052.html'),
    'S_MORAIBI': ('日本損害保険協会 もらい火で家が焼けたら', 'https://www.sonpo.or.jp/wakaru/seminar/koredake/point7.html'),
    'S_JISHINKASAI': ('日本損害保険協会 地震による火災と地震保険', 'https://www.sonpo.or.jp/wakaru/seminar/koredake/point5.html'),
    'S_JISHIN': ('日本損害保険協会 地震保険', 'https://www.sonpo.or.jp/wakaru/seminar/kaisetsu/004.html'),
    'S_JISHINQA': ('日本損害保険協会 損害保険Q&A 問67（地震保険）', 'https://soudanguide.sonpo.or.jp/home/q067.html'),
    'MOF_JISHIN': ('財務省 地震保険制度（資料）', 'https://www.mof.go.jp/policy/financial_system/earthquake_insurance/material2-4.pdf'),
    'M_JIBAI': ('国土交通省 自賠責保険・共済ってどんなもの？', 'https://www.mlit.go.jp/jidosha/jibaiseki/about/overview/index.html'),
    'S_CAR': ('日本損害保険協会 自動車保険', 'https://www.sonpo.or.jp/insurance/car/index.html'),
    'S_TAIJIN': ('日本損害保険協会 損害保険Q&A 問7（対人賠償責任保険）', 'https://soudanguide.sonpo.or.jp/car/q007.html'),
    'S_BODY': ('日本損害保険協会 損害保険Q&A からだの保険・他', 'https://soudanguide.sonpo.or.jp/body/pdf/book_soudan_body.pdf'),
    'S_KOJINBAI': ('日本損害保険協会 個人賠償責任保険', 'https://www.sonpo.or.jp/wakaru/seminar/kaisetsu/009.html'),
    'J_GAN': ('生命保険文化センター がん保険', 'https://www.jili.or.jp/knows_learns/kind/main/34.html'),
    'J_SENSHIN': ('生命保険文化センター 先進医療特約', 'https://www.jili.or.jp/knows_learns/kind/special/9262.html'),
    'J_SENSHIN2': ('生命保険文化センター 先進医療とは', 'https://www.jili.or.jp/lifeplan/lifesecurity/1204.html'),
    'NTA1140': ('国税庁 タックスアンサー No.1140 生命保険料控除', NTA('shotoku/1140.htm')),
    'NTA1141': ('国税庁 タックスアンサー No.1141 生命保険料控除の対象となる契約', NTA('shotoku/1141.htm')),
    'NTA1145': ('国税庁 タックスアンサー No.1145 地震保険料控除', NTA('shotoku/1145.htm')),
    'NTA1750': ('国税庁 タックスアンサー No.1750 死亡保険金を受け取ったとき', NTA('shotoku/1750.htm')),
    'NTA1755': ('国税庁 タックスアンサー No.1755 満期保険金を受け取ったとき', NTA('shotoku/1755.htm')),
    'NTA4114': ('国税庁 タックスアンサー No.4114 相続税の課税対象になる死亡保険金', NTA('sozoku/4114.htm')),
    'KOBE_JUMIN': ('神戸市 個人市県民税の所得控除', 'https://www.city.kobe.lg.jp/a83576/kurashi/tax/shikenminze/syotoku/index.html'),
    'J_HIKAZEI': ('生命保険文化センター Q&A（非課税となる給付金）', 'https://www.jili.or.jp/knows_learns/q_a/tax/tax_q2.html'),
    # --- C1（経済・金融の基本・預貯金・債券・株式）で確認したページ ---
    'CAO_DI': ('内閣府 景気動向指数の利用の手引', 'https://www.esri.cao.go.jp/jp/stat/di/di3.html'),
    'DIGI_GDP': ('デジタル庁 GDPダッシュボードを読み解くための事前知識（国民経済計算は内閣府）', 'https://www.digital.go.jp/resources/japandashboard/gdp-introduction'),
    'BOJ_TANKAN': ('日本銀行 教えて！にちぎん「短観」とは何ですか？', 'https://www.boj.or.jp/about/education/oshiete/statistics/h12.htm'),
    'BOJ_DI': ('日本銀行 教えて！にちぎん 短観で使われている「D.I.」とは何ですか？', 'https://www.boj.or.jp/about/education/oshiete/statistics/h13.htm'),
    'BOJ_BUKKA': ('日本銀行 教えて！にちぎん 物価に関する統計にはどのようなものがありますか？', 'https://www.boj.or.jp/about/education/oshiete/statistics/h14.htm'),
    'BOJ_MONEY': ('日本銀行 教えて！にちぎん「マネーストック」とは何ですか？', 'https://www.boj.or.jp/announcements/education/oshiete/statistics/h07.htm/'),
    'BOJ_OPE': ('日本銀行 教えて！にちぎん オペレーション（公開市場操作）の種類', 'https://www.boj.or.jp/announcements/education/oshiete/seisaku/b34.htm/'),
    'BOJ_SEISAKU': ('日本銀行 教えて！にちぎん 金融政策とは何ですか？', 'https://www.boj.or.jp/about/education/oshiete/seisaku/b26.htm'),
    'STAT_CPI': ('総務省統計局 統計FAQ 消費者物価指数（CPI）', 'https://www.stat.go.jp/library/faq/faq17/faq17a03.html'),
    'JF_KEIZAI': ('J-FLEC 大学連携講座資料「第4回 お金と経済」', 'https://www.j-flec.go.jp/wpimages/uploads/collaborative-courses004_202412.pdf'),
    'ZG_KINYU': ('全国銀行協会「銀行の金融商品・サービス」（2023年12月改訂、J-FLEC掲載）', 'https://www.j-flec.go.jp/wpimages/uploads/%E9%8A%80%E8%A1%8C%E3%81%AE%E9%87%91%E8%9E%8D%E5%95%86%E5%93%81%E3%83%BB%E3%82%B5%E3%83%BC%E3%83%93%E3%82%B9%EF%BC%884.2MB%EF%BC%89.pdf'),
    'MOF_KOKUSAI': ('財務省 個人向け国債 商品概要', 'https://www.mof.go.jp/jgbs/individual/kojinmuke/main/outline/index.html'),
    'JS_KINRI': ('日本証券業協会 投資の時間「債券価格と金利って、どういう関係なの？」', 'https://www.j-flec.go.jp/links/jikan/qa/013.html'),
    'JS_KAKUZUKE': ('日本証券業協会 投資の時間「債券の格付けについて」', 'https://www.j-flec.go.jp/links/jikan/qa/046.html'),
    'JS_RIMAWARI': ('日本証券業協会 用語「（債券の）利回り」（式は定義から計算して確認）', 'https://www.jsda.or.jp/shijyo/seido/jishukisei/words/0277.html'),
    'JS_WARIBIKI': ('日本証券業協会 投資の時間 用語集「割引債」', 'https://www.j-flec.go.jp/links/jikan/word/150.html'),
    'JPX_BAIBAI': ('日本取引所グループ 売買成立の方法', 'https://www.jpx.co.jp/equities/trading/domestic/04.html'),
    'JPX_SHURUI': ('日本取引所グループ 売買の種類（普通取引の決済）', 'https://www.jpx.co.jp/equities/trading/domestic/02.html'),
    'JPX_TANI': ('日本取引所グループ 売買単位', 'https://www.jpx.co.jp/equities/trading/domestic/03.html'),
    'JPX_NIKKEI': ('日本取引所グループ 用語集「日経平均株価」', 'https://www.jpx.co.jp/glossary/na/337.html'),
    'JPX_TOPIX': ('日本取引所グループ TOPIX（東証株価指数）', 'https://www.jpx.co.jp/markets/indices/topix/'),
    'JPX_HAITOSEIKO': ('日本取引所グループ 用語集「配当性向」', 'https://www.jpx.co.jp/glossary/ha/353.html'),
    'JS_PER': ('日本証券業協会 投資の時間 用語集「PER」', 'https://www.j-flec.go.jp/links/jikan/word/116.html'),
    'JS_PBR': ('日本証券業協会 投資の時間 用語集「PBR」', 'https://www.j-flec.go.jp/links/jikan/word/117.html'),
    'JS_ROE': ('日本証券業協会 投資の時間 用語集「ROE」', 'https://www.j-flec.go.jp/links/jikan/word/001.html'),
    'JS_HAITO': ('日本証券業協会 投資の時間 用語集「配当利回り」', 'https://www.j-flec.go.jp/links/jikan/word/111.html'),
    # --- C2（投資信託・外貨・ポートフォリオ・税金・NISA・セーフティネット・関連法規）で確認したページ ---
    'JF_TOSHIN': ('J-FLEC「投資信託」（2026年5月版）', 'https://j-flec.go.jp/wpimages/uploads/investment-trust_202605-4.pdf'),
    'JF_RISK': ('J-FLEC 大学連携講座資料「投資信託の仕組みと特徴 分散投資の意義」', 'https://www.j-flec.go.jp/wpimages/uploads/collaborative-courses010_202412.pdf'),
    'ZG_GAIKA': ('全国銀行協会 外貨預金の特徴を知る', 'https://www.zenginkyo.or.jp/article/tag-c/5204/'),
    'GPIF_BUNSAN': ('GPIF 分散投資の意義③', 'https://www.gpif.go.jp/gpif/diversification3.html'),
    'GPIF_WORDS': ('GPIF 用語集（相関係数）', 'https://www.gpif.go.jp/gpif/words/sa.html'),
    'NTA1310': ('国税庁 タックスアンサー No.1310 預貯金の利子の課税', NTA('shotoku/1310.htm')),
    'NTA1330': ('国税庁 タックスアンサー No.1330 配当金を受け取ったとき', NTA('shotoku/1330.htm')),
    'NTA1463': ('国税庁 タックスアンサー No.1463 株式等を譲渡したときの課税', NTA('shotoku/1463.htm')),
    'NTA1474': ('国税庁 タックスアンサー No.1474 上場株式等の譲渡損失の損益通算及び繰越控除', NTA('shotoku/1474.htm')),
    'NTA1476': ('国税庁 タックスアンサー No.1476 特定口座制度', NTA('shotoku/1476.htm')),
    'NISA_SUM': ('金融庁 NISA特設ウェブサイト 新しいNISAの概要', 'https://www.fsa.go.jp/policy/nisa2/about/nisa2024/summary.pdf'),
    'NISA_SLIDE': ('金融庁 新しいNISA（説明資料 2024年6月）', 'https://www.fsa.go.jp/policy/nisa2/about/nisa2024/slide_202406.pdf'),
    'DIC_HANI': ('預金保険機構 保護される預金等の範囲', 'https://www.dic.go.jp/yokinsha/page_000109.html'),
    'JS_HOGO': ('日本証券業協会 用語「投資者保護基金」', 'https://www.jsda.or.jp/shijyo/seido/jishukisei/words/0321.html'),
    'JS_TOSAN': ('日本証券業協会 投資の時間「証券会社が倒産した場合」', 'https://www.j-flec.go.jp/links/jikan/qa/002.html'),
    'FSA_HANBAI': ('金融庁 金融商品の販売等に関する法律の概要（現 金融サービス提供法）', 'https://www.fsa.go.jp/p_mof/houan/hou11a.htm'),
    'FSA_ACCESS45': ('金融庁 アクセスFSA 第45号（金融商品取引法・金融商品販売法の改正）', 'https://www.fsa.go.jp/access/18/200608c.html'),
    'FSA_TEKIGO': ('金融庁 金融商品取引法の疑問に答えます（2008年2月）', 'https://www.fsa.go.jp/policy/br/20080221.pdf'),
    'SAPPORO_SHOKEI': ('札幌市 消費者契約法の解説資料', 'https://www.city.sapporo.jp/shohi/01-shohi/06-keihatsu/details/documents/05-03-syokeihou.pdf'),
    # --- D1（所得税のしくみ・10種類の所得）で確認したページ ---
    'NTA1000': ('国税庁 タックスアンサー No.1000 所得税のしくみ', NTA('shotoku/1000.htm')),
    'NTA2010': ('国税庁 タックスアンサー No.2010 納税義務者と課税所得の範囲（居住者・非居住者）', NTA('shotoku/2010.htm')),
    'NTA2878': ('国税庁 タックスアンサー No.2878 国内源泉所得の範囲', NTA('gensen/2878.htm')),
    'NTA2260': ('国税庁 タックスアンサー No.2260 所得税の税率', NTA('shotoku/2260.htm')),
    'NTA2011': ('国税庁 タックスアンサー No.2011 非課税所得', NTA('shotoku/2011.htm')),
    'NTA2582': ('国税庁 タックスアンサー No.2582 電車・バスなどの通勤手当の非課税限度額', NTA('gensen/2582.htm')),
    'NTA1313': ('国税庁 タックスアンサー No.1313 障害者等の少額預金の利子所得等の非課税制度', NTA('shotoku/1313.htm')),
    'NTA1605': ('国税庁 タックスアンサー No.1605 遺族の方に支給される公的年金等', NTA('shotoku/1605.htm')),
    'NTA_KOYO': ('国税庁 質疑応答事例（失業者の退職手当の課税関係：雇用保険の失業等給付は非課税）', 'https://www.nta.go.jp/law/shitsugi/shotoku/01/09.htm'),
    'NTA1300': ('国税庁 タックスアンサー No.1300 所得の区分のあらまし', NTA('shotoku/1300.htm')),
    'NTA1370': ('国税庁 タックスアンサー No.1370 不動産収入を受け取ったとき（不動産所得）', NTA('shotoku/1370.htm')),
    'NTA_JIGYO': ('国税庁 確定申告の手引き 事業所得（営業等・農業）', 'https://www.nta.go.jp/taxes/shiraberu/shinkoku/tebiki/2025/03/order2/3-2_01.htm'),
    'NTA1410': ('国税庁 タックスアンサー No.1410 給与所得控除', NTA('shotoku/1410.htm')),
    'NTA1420': ('国税庁 タックスアンサー No.1420 退職金を受け取ったとき（退職所得）', NTA('shotoku/1420.htm')),
    'NTA1460': ('国税庁 タックスアンサー No.1460 ゴルフ会員権などを譲渡したとき（総合課税の譲渡所得）', NTA('shotoku/1460.htm')),
    'NTA3202': ('国税庁 タックスアンサー No.3202 譲渡所得の計算のしかた（分離課税）', NTA('joto/3202.htm')),
    'NTA3208': ('国税庁 タックスアンサー No.3208 長期譲渡所得の税額の計算', NTA('joto/3208.htm')),
    'NTA3211': ('国税庁 タックスアンサー No.3211 短期譲渡所得の税額の計算', NTA('joto/3211.htm')),
    'NTA_SANRIN': ('国税庁 確定申告の手引き 山林所得用（令和6年分）', 'https://www.nta.go.jp/taxes/shiraberu/shinkoku/tebiki/2024/pdf/P/P1.pdf'),
    'NTA1490': ('国税庁 タックスアンサー No.1490 一時所得', NTA('shotoku/1490.htm')),
    'NTA1600': ('国税庁 タックスアンサー No.1600 公的年金等の課税関係', NTA('shotoku/1600.htm')),
    'KURASHI_NENKIN': ('国税庁 暮らしの税情報（令和8年度版）年金収入の所得計算', 'https://www.nta.go.jp/publication/pamph/koho/kurashi/html/03_1.htm'),
    # --- D2（損益通算・所得控除・税額控除・申告・住民税）で確認したページ ---
    'NTA2250': ('国税庁 タックスアンサー No.2250 損益通算', NTA('shotoku/2250.htm')),
    'NTA2070': ('国税庁 タックスアンサー No.2070 青色申告制度', NTA('shotoku/2070.htm')),
    'NTA2075': ('国税庁 タックスアンサー No.2075 青色事業専従者給与と事業専従者控除', NTA('shotoku/2075.htm')),
    'NTA1199': ('国税庁 タックスアンサー No.1199 基礎控除', NTA('shotoku/1199.htm')),
    'NTA1191': ('国税庁 タックスアンサー No.1191 配偶者控除', NTA('shotoku/1191.htm')),
    'NTA1195': ('国税庁 タックスアンサー No.1195 配偶者特別控除', NTA('shotoku/1195.htm')),
    'NTA1180': ('国税庁 タックスアンサー No.1180 扶養控除', NTA('shotoku/1180.htm')),
    'NTA1177': ('国税庁 タックスアンサー No.1177 特定親族特別控除', NTA('shotoku/1177.htm')),
    'NTA1160': ('国税庁 タックスアンサー No.1160 障害者控除', NTA('shotoku/1160.htm')),
    'NTA1170': ('国税庁 タックスアンサー No.1170 寡婦控除', NTA('shotoku/1170.htm')),
    'NTA1171': ('国税庁 タックスアンサー No.1171 ひとり親控除', NTA('shotoku/1171.htm')),
    'NENCHO_KOJO': ('国税庁 令和8年分 年末調整のしかた（社会保険料控除・小規模企業共済等掛金控除）', 'https://www.nta.go.jp/publication/pamph/gensen/nencho2026/pdf/107.pdf'),
    'NTA1120': ('国税庁 タックスアンサー No.1120 医療費を支払ったとき（医療費控除）', NTA('shotoku/1120.htm')),
    'NTA1122': ('国税庁 タックスアンサー No.1122 医療費控除の対象となる医療費', NTA('shotoku/1122.htm')),
    'NTA1129': ('国税庁 タックスアンサー No.1129 セルフメディケーション税制', NTA('shotoku/1129.htm')),
    'NTA1150': ('国税庁 タックスアンサー No.1150 一定の寄附金を支払ったとき（寄附金控除）', NTA('shotoku/1150.htm')),
    'SOUMU_FURUSATO': ('総務省 ふるさと納税のしくみ（税金の控除について）', 'https://www.soumu.go.jp/main_sosiki/jichi_zeisei/czaisei/czaisei_seido/furusato/mechanism/deduction.html'),
    'TEBIKI_ZASSON': ('国税庁 確定申告の手引き 雑損控除', 'https://www.nta.go.jp/taxes/shiraberu/shinkoku/tebiki/2025/03/order3/3-3_23.htm'),
    'NTA1211': ('国税庁 タックスアンサー No.1211-1 住宅の新築等をし令和4年以降に居住した場合（住宅借入金等特別控除）', NTA('shotoku/1211-1.htm')),
    'KURASHI_JUTAKU': ('国税庁 暮らしの税情報（令和8年度版）住宅借入金等特別控除', 'https://www.nta.go.jp/publication/pamph/koho/kurashi/html/05_2.htm'),
    'NTA1250': ('国税庁 タックスアンサー No.1250 配当所得があるとき（配当控除）', NTA('shotoku/1250.htm')),
    'NTA1900': ('国税庁 タックスアンサー No.1900 給与所得者で確定申告が必要な人', NTA('shotoku/1900.htm')),
    'SOUMU_JUMIN': ('総務省 個人住民税', 'https://www.soumu.go.jp/main_sosiki/jichi_zeisei/czaisei/czaisei_seido/150790_06.html'),
    'NTA_FUKA': ('国税庁 税の学習資料（申告納税方式と賦課課税方式）', 'https://www.nta.go.jp/publication/tenji/pdf/07.pdf'),
    'OSAKA_JIGYO': ('大阪府 個人事業税', 'https://www.pref.osaka.lg.jp/zei/alacarte/kojnjgyo.html'),
    # --- E1（土地の価格・登記・取引・建築・借地借家・区分所有・農地）で確認したページ ---
    'HKD_CHIKA': ('北海道 地価調査・地価公示について', 'https://www.pref.hokkaido.lg.jp/ss/stt/79705.html'),
    'MLIT_CHOSA': ('国土交通省 令和8年都道府県地価調査の公表', 'https://www.mlit.go.jp/page/kanbo01_hy_011107.html'),
    'NTA_ROSEN': ('国税庁 令和8年分 路線価等の公開', 'https://www.nta.go.jp/information/release/kokuzeicho/2026/rosenka/index.htm'),
    'SOUMU_HYOKA': ('総務省 固定資産税の評価替えへの対応', 'https://www.soumu.go.jp/main_sosiki/jichi_zeisei/czaisei/czaisei_seido/149767_09.html'),
    'MOJ_TOKI': ('法務省 不動産登記のABC', 'https://www.moj.go.jp/MINJI/minji02.html'),
    'MLIT_KOSHIN': ('国土交通政策研究所報 第64号「土地の所有者把握のために」（登記の公信力）', 'https://www.mlit.go.jp/pri/kikanshi/pdf/2017/64-1.pdf'),
    'MOJ_KUBUN': ('法務省 改正区分所有法の概要（令和8年4月1日施行）', 'https://www.moj.go.jp/content/001460460.pdf'),
    'OTA_KENPEI': ('大田区 建ぺい率と容積率', 'https://www.city.ota.tokyo.jp/seikatsu/sumaimachinami/kenchiku/tatemono_tyuuikisei/kenpeiyoseki.html'),
    # --- E2（不動産の税金・有効活用・利回り）で確認したページ ---
    'SHIZUOKA_SHUTOKU': ('静岡県 不動産取得税を納める額', 'https://www.pref.shizuoka.jp/kurashikankyo/zei/kenzeigaiyou/1002337/1011901.html'),
    'KANAGAWA_SHUTOKU': ('神奈川県 住宅を取得したときの不動産取得税の軽減', 'https://www.pref.kanagawa.jp/zei/kenzei/a001/b011/002.html'),
    'NTA7191': ('国税庁 タックスアンサー No.7191 登録免許税の税額表', NTA('inshi/7191.htm')),
    'NTA7101': ('国税庁 タックスアンサー No.7101 印紙税の課税文書', NTA('inshi/7101.htm')),
    'NTA_SHOHI_TOCHI': ('消費税法基本通達 第6章第1節 土地等の譲渡及び貸付け関係（国税庁）', 'https://www.nta.go.jp/law/tsutatsu/kihon/shohi/06/01.htm'),
    'NTA_SHOHI_JUTAKU': ('消費税法基本通達 第6章第13節 住宅の貸付け関係（国税庁）', 'https://www.nta.go.jp/law/tsutatsu/kihon/shohi/06/13.htm'),
    'SOUMU_TOSHIKEI': ('総務省 都市計画税', 'https://www.soumu.go.jp/main_sosiki/jichi_zeisei/czaisei/czaisei_seido/149767_10.html'),
    'NAGOYA_TOSHIKEI': ('名古屋市 固定資産税・都市計画税（土地）', 'https://www.city.nagoya.jp/kurashi/zeikin/1037356/1011931/1011964.html'),
    'KATSUYO_HOSHIKI': ('国土交通省掲載資料「不動産鑑定士の専門性を活かした業務の事例」（日本不動産研究所）', 'https://www.mlit.go.jp/common/001204446.pdf'),
    'SHINJUKU_SHINTAKU': ('新宿区 土地信託（土地信託を行う理由）', 'https://www.city.shinjuku.lg.jp/kusei/file06_00017.html'),
    'KANTEI': ('国土交通省 不動産鑑定評価基準（収益還元法・純収益）', 'https://www.mlit.go.jp/common/001204035.pdf'),
    'NTA3258': ('国税庁 タックスアンサー No.3258 取得費が分からないとき', NTA('joto/3258.htm')),
    'NTA3302': ('国税庁 タックスアンサー No.3302 マイホームを売ったときの特例', NTA('joto/3302.htm')),
    'NTA3305': ('国税庁 タックスアンサー No.3305 マイホームを売ったときの軽減税率の特例', NTA('joto/3305.htm')),
    'NTA3306': ('国税庁 タックスアンサー No.3306 被相続人の居住用財産（空き家）を売ったときの特例', NTA('joto/3306.htm')),
    'NTA3355': ('国税庁 タックスアンサー No.3355 特定のマイホームを買い換えたときの特例', NTA('joto/3355.htm')),
    # --- F1（贈与・相続と法律）で確認したページ ---
    'MINPO_PDF': ('民法（e-Gov法令検索 PDF・令和8年6月24日時点）', 'https://laws.e-gov.go.jp/data/Act/129AC0000000089/637374_1/129AC0000000089_20260624_508AC0000000045_h1.pdf'),
    'NTA4402': ('国税庁 タックスアンサー No.4402 贈与税がかかる場合', NTA('zoyo/4402.htm')),
    'NTA4405': ('国税庁 タックスアンサー No.4405 贈与税がかからない場合', NTA('zoyo/4405.htm')),
    'NTA4408': ('国税庁 タックスアンサー No.4408 贈与税の計算と税率（暦年課税）', NTA('zoyo/4408.htm')),
    'KURASHI_ZOYO': ('国税庁 暮らしの税情報（令和8年度版）財産をもらったとき', 'https://www.nta.go.jp/publication/pamph/koho/kurashi/html/05_4.htm'),
    'NTA4452': ('国税庁 タックスアンサー No.4452 夫婦の間で居住用の不動産を贈与したときの配偶者控除', NTA('zoyo/4452.htm')),
    'NTA4103': ('国税庁 タックスアンサー No.4103 相続時精算課税の選択', NTA('sozoku/4103.htm')),
    'NTA4508': ('国税庁 タックスアンサー No.4508 直系尊属から住宅取得等資金の贈与を受けた場合の非課税', NTA('sozoku/4508.htm')),
    'NTA4510': ('国税庁 タックスアンサー No.4510 直系尊属から教育資金の一括贈与を受けた場合の非課税', NTA('zoyo/4510.htm')),
    'NTA4511': ('国税庁 タックスアンサー No.4511 直系尊属から結婚・子育て資金の一括贈与を受けた場合の非課税', NTA('zoyo/4511.htm')),
    'MOF_R8': ('財務省 令和8年度税制改正の大綱（資産課税）', 'https://www.mof.go.jp/tax_policy/tax_reform/outline/fy2026/08taikou_02.htm'),
    'COURT_HOKI': ('裁判所 相続の放棄の申述', 'https://www.courts.go.jp/saiban/syurui/syurui_kazi/kazi_06_13/index.html'),
    'COURT_KENNIN': ('裁判所 遺言書の検認', 'https://www.courts.go.jp/saiban/syurui/syurui_kazi/kazi_06_17/index.html'),
    'COURT_BUNKATSU': ('裁判所 遺産分割調停', 'https://www.courts.go.jp/saiban/syurui/syurui_kazi/kazi_07_12/index.html'),
    'COURT_BUNKATSU_QA': ('山口家庭裁判所 遺産分割Q&A（分割の方法）', 'https://www.courts.go.jp/yamaguchi/vc-files/yamaguchi/file/262-isan-bunkatu-QandA.pdf'),
    'MOJ_IGON': ('法務省 自筆証書遺言書保管制度（遺言書保管制度とは？）', 'https://www.moj.go.jp/MINJI/01.html'),
    'MOJ_HOTEI': ('法務省 成年後見制度Q&A（法定後見制度について）', 'https://www.moj.go.jp/MINJI/a02.html'),
    'MOJ_NINI': ('法務省 成年後見制度Q&A（任意後見制度について）', 'https://www.moj.go.jp/MINJI/a03.html'),
    # --- F2（相続税・財産評価・事業承継）で確認したページ ---
    'SHIKATA': ('国税庁 相続税の申告のしかた（令和8年分用）', 'https://www.nta.go.jp/publication/pamph/sozoku/shikata-sozoku2026/pdf/shikata03.pdf'),
    'SHIKATA_SHOKIBO': ('国税庁 相続税の申告のしかた（令和8年分用）小規模宅地等の特例', 'https://www.nta.go.jp/publication/pamph/sozoku/shikata-sozoku2026/pdf/shikata04.pdf'),
    'SHIKATA_JIGYO': ('国税庁 相続税の申告のしかた（令和8年分用）非上場株式等の納税猶予', 'https://www.nta.go.jp/publication/pamph/sozoku/shikata-sozoku2026/pdf/shikata09.pdf'),
    'NTA4102': ('国税庁 タックスアンサー No.4102 相続税がかかる場合', NTA('sozoku/4102.htm')),
    'NTA4152': ('国税庁 タックスアンサー No.4152 相続税の計算', NTA('sozoku/4152.htm')),
    'NTA4157': ('国税庁 タックスアンサー No.4157 相続税額の2割加算', NTA('sozoku/4157.htm')),
    'NTA4158': ('国税庁 タックスアンサー No.4158 配偶者の税額の軽減', NTA('sozoku/4158.htm')),
    'NTA4161': ('国税庁 タックスアンサー No.4161 贈与財産の加算と税額控除（暦年課税）', NTA('sozoku/4161.htm')),
    'NTA4117': ('国税庁 タックスアンサー No.4117 相続税の課税対象になる死亡退職金', NTA('sozoku/4117.htm')),
    'NTA4211': ('国税庁 タックスアンサー No.4211 相続税の延納', NTA('sozoku/4211.htm')),
    'NTA_ENNO': ('国税庁 延納・物納', 'https://www.nta.go.jp/taxes/nozei/enno-butsuno/01.htm'),
    'NTA4602': ('国税庁 タックスアンサー No.4602 土地家屋の評価', NTA('sozoku/4602.htm')),
    'NTA4604': ('国税庁 タックスアンサー No.4604 路線価方式による宅地の評価', NTA('hyoka/4604.htm')),
    'NTA4613': ('国税庁 タックスアンサー No.4613 貸宅地の評価', NTA('hyoka/4613.htm')),
    'NTA4614': ('国税庁 タックスアンサー No.4614 貸家建付地の評価', NTA('hyoka/4614.htm')),
    'NTA4632': ('国税庁 タックスアンサー No.4632 上場株式の評価', NTA('hyoka/4632.htm')),
    'NTA4638': ('国税庁 タックスアンサー No.4638 取引相場のない株式の評価', NTA('hyoka/4638.htm')),
    'NTA4660': ('国税庁 タックスアンサー No.4660 生命保険契約に関する権利の評価', NTA('hyoka/4660.htm')),
    'HYOKA_YOKIN': ('財産評価基本通達 203 預貯金の評価（国税庁）', 'https://www.nta.go.jp/law/tsutatsu/kihon/sisan/hyoka_new/08/08.htm'),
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

def _q(id, kid, topic, stage, kind, question, choices, answer, expl, cexp, hint='', src='TAXANS', ref='', enemy=None, pool='practice', town=None, subject=None, shuffle=None):
    town = town or _cur['town']
    assert 0 <= answer < len(choices) and len(cexp) == len(choices), id
    assert id not in {x['id'] for x in Q}, id
    t, u = SRC[src]
    Q.append(dict(id=id, pool=pool, kind=kind, enemy=enemy, mock_set=None, subject=subject or SUBJ[town[0]], topic=topic,
        knowledge_id=kid, town=town, stage=stage, difficulty=1, question=question, choices=choices, answer=answer, shuffle=shuffle or ('none' if choices == ['適切', '不適切'] else 'all'),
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
    _q(id, kid, topic, stage, 'mcq5', statement + '（適切か、不適切か）', ['適切', '不適切'], 0 if ok else 1, expl, ce, hint, src, ref, shuffle='none')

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

def jitsugi(id, kid, sheet, question, choices, ans, expl, cexp, src='TAXANS', ref=''):
    """実技（日本FP協会・資産設計提案業務）の練習問題（模試専用、tools/tt_J.py に書く）。sheet は資料（家族・保険証券・収支など。改行は \\n）、
    question はその資料を読んで答える問い。choices は3つ（3級の実技は三答択一が中心）。kid は資料の中身にあたる町の knowledge_id。"""
    assert len(choices) == 3, id
    _q(id, kid, 'mock', 0, 'mcq5', '【資料】\n' + sheet + '\n\n' + question, choices, ans, expl, cexp, '', src, ref, pool='mock', town='J1')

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
