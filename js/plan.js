// 運行計画パズル：SAごとに休憩の長さを決めて、連続運転時間・拘束時間・到着時刻を守る運行を組み立てる
// min は運転時間（分）。pre は始業から出発までの作業（点呼・点検など）、post は到着後の作業（荷おろし・点呼など）
export const PLANS = [
  { id: 'u1', name: '東京→仙台（1便）', need: 'R3-1', start: 8 * 60, pre: 30, post: 60, deadline: null,
    intro: '本社から仙台営業所へ、部品を運ぶ。荷おろしまで終えたら、その日の勤務は終わり。',
    legs: [{ to: '佐野SA', min: 90 }, { to: '安達太良SA', min: 120 }, { to: '仙台営業所', min: 80 }] },
  { id: 'u2', name: '名古屋→大阪→神戸（2か所おろし）', need: 'R3-1', start: 7 * 60, pre: 30, post: 40, mid: { at: 1, min: 40, label: '大阪で荷おろし' }, deadline: null,
    intro: '名古屋から大阪で半分おろし、残りを神戸へ。荷おろしの時間は、運転の中断に数えてよい（運転していないから）。',
    legs: [{ to: '大阪の配送先', min: 150 }, { to: '西宮名塩SA', min: 120 }, { to: '神戸営業所', min: 30 }] },
  { id: 'u3', name: '広島→福岡（雨の日）', need: 'R3-1', start: 9 * 60, pre: 30, post: 60, deadline: null,
    intro: '雨で道が混み、いつもより時間がかかる予定。運転時間が長くなるぶん、中断の取り方に気をつけよう。',
    legs: [{ to: '小谷SA', min: 70 }, { to: '下松SA', min: 110 }, { to: '壇之浦PA', min: 100 }, { to: '福岡営業所', min: 60 }] },
  { id: 'u4', name: '東京→大阪（長距離）', need: 'R3-1', start: 5 * 60, pre: 30, post: 60, deadline: null,
    intro: '東京から大阪まで、1日で運ぶ長い運行。4時間ごとに中断が必要になる。拘束時間（始業から終業まで）にも気をつけよう。',
    legs: [{ to: '足柄SA', min: 90 }, { to: '浜名湖SA', min: 130 }, { to: '刈谷PA', min: 70 }, { to: '草津PA', min: 120 }, { to: '大阪の配送先', min: 50 }] },
  { id: 'u5', name: 'ゴリオシ物流の依頼', need: 'P2-1', start: 6 * 60, pre: 30, post: 60, deadline: 12 * 60, gorioshi: true,
    intro: 'ゴリオシ物流から「東京から大阪まで、昼の12時に必ず着け」と電話が来た。運転だけで7時間以上かかる道のりだ……。',
    legs: [{ to: '足柄SA', min: 90 }, { to: '浜名湖SA', min: 130 }, { to: '刈谷PA', min: 70 }, { to: '草津PA', min: 120 }, { to: '大阪の配送先', min: 50 }] },
];
export const hm = m => `${Math.floor(m / 60) % 24}:${String(m % 60).padStart(2, '0')}`;
// 連続運転の判定：運転4時間をこえる前に、10分以上の中断を合計30分以上とれているか
export function checkRun(steps) {
  let drive = 0, brk = 0; const bad = [];
  for (const s of steps) {
    if (s.type === 'drive') { drive += s.min; if (drive > 240 && brk < 30) { bad.push(s.to); drive = 0; brk = 0; } }
    else if (s.min >= 10) { brk += s.min; if (brk >= 30) { drive = 0; brk = 0; } }
  }
  return bad;
}
