# 引き継ぎメモ（FP3級RPG「こもれび相談所」）

新しいチャットで続けるときは「docs/HANDOVER.md を読んで続けて」と伝えてください。

## 1. 概要
- 3級FP技能検定（学科）を学ぶRPG。宅建RPG（kenji111w-tech/takken-rpg 1.0.1）のエンジンとツールをコピーして作っている（ツールのファイル名は tk_*・tt_* のまま）。
- 仕様書：docs/SPEC.md。法令の事実：docs/FACTS.md（公式資料で確認したものだけを問題に使う）。

## 2. ユーザーとの約束（乙4・衛生・運管と同じ）
- 返事は日本語。毎回、最後に「次やること」（なければ指示を仰ぐ）と時刻を書く。報告したら、毎回そのまま次の作業へ進む。
- 4時間ごとに、正直に進み具合を報告する（send_later で予約）。
- 「作業を止めて下さい」と言われるまで作業を続ける。質問・意見が必要なとき以外は、おすすめで進めてよい。
- 教えてから問う。魔物の名前で中身がわかるようにする。札はキーワード・数字だけ、大きく。
- 公式サイト（e-Gov など）を読む許可はもらっている。
- 個人的な事情は、公開リポジトリに書かない。
- エージェントは同時に1人まで。大きな変更のあとは、別のテスト係エージェント（1人）で確認する。
- Fable は使わない。使用量を節約する。

## 3. 作り方
- 町ごとの中身：tools/tt_<町>.py（関数は tools/tk_content.py）。点検：`python3 tools/check_town.py A1`
- 世界・問題：`cd tools && python3 tk_world.py`（data/world.json と data/questions.json）。町を FACTS と照合したら tk_world.py の REVIEWED に入れる
- 仲間・合言葉・出題範囲表：`cd tools && python3 tk_chars.py`
- 町の地図：tools/tk_city.py（`python3 tk_city.py` で文字の地図を表示）
- 物語の骨組み（先生トキ・仲間の加入・技・試験の説明）：tools/tk_story.py
- 魔物の絵：町ファイルの art（形 b・色 c・表情 m・小物 p）。上書きは tools/tk_art.py
- テスト：ポート8769でサーバーを立てて `python3 tools/uslice.py A1`（町ごとの通しテスト）、tools/check_taught.py、tools/check_data.py
- あそびば：js/minidata.js（共通エンジン js/mini.js は乙4・衛生・運管と同じ）

## 4. 今の状態
- 2026-12-08 0時ごろ：実技模試（日本FP協会・資産設計提案業務、20問・60分、1問5点）を2回分（tools/tt_J.py の jitsugi、town='J1'）。exam.json の forms.jitsugi（points=5）。実技は学科の推奨条件に数えない。全884問（冒険604・学科模試240・実技40）。あそびば7つ。
- 2026-12-07 22:55：テスト係2回（全体テスト・再テスト）の指摘を直した。本番模試は各回・各分野で○×5・三択5、○×が先（tk_world.py の mock_set と js/exam.js の halfTF・tfFirst）。○×は shuffle='none'。新しい地区では着いたらすぐ仲間が加わる（game.js の joinAt）。ストア画像は tools/store_shots_raw.py → store_shots_frame.py（/tmp/fss/store）。アプリ版 native/（アプリID jp.fp3rpg.app は仮）。模試を4回分に増やした（各町 M11〜M20、全844問＝冒険604・模試240）。各回・各分野・○×/三択とも5問ずつ（tk_world.py の mock_set、町ごとに回をずらす）。
- 2026-12-07 夜：12町（A1〜F2）と導入（V0）ができた。724問（冒険604・模試120＝本番模試2回分）、すべて docs/FACTS.md と照合して verified。各町の通しテストは no errors、F2 のあとエンディング。あそびば7つ（係数・保険金の税金・株の指標・所得しわけ・損益通算・土地の4つの価格・配偶者の相続分）。版 0.1.0-proto。
- 2026-12-07 開始：エンジンを宅建からコピーし、FP用に名前・試験条件（60問・90分・36点）・物語の骨組み・地図を差しかえた。町の中身（tt_A1〜F2）を順に作っている。リポジトリはまだ GitHub に作っていない（ユーザーに作ってもらう）。
