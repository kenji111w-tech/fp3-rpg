# 試作の通しテスト：はじめから→オープニング→医務室（チュートリアル戦）→草原→ミャクの町→仲間→現場1つ
import asyncio, sys
from playwright.async_api import async_playwright
ACC = float(__import__('os').environ.get('ACC', '1'))   # 正解を選ぶ割合（0〜1）。付けなければ 1＝いつも正解。0.5 ならまちがいの多い遊び方
PORT = int(__import__('os').environ.get('PORT', 8769))
STEP = """(acc) => { const g=window.__game, ui=document.getElementById('ui');
  const res = ui.querySelector('.quiz.result'); if (res) { res.querySelector('.item').click(); return 'next'; }
  const qz = ui.querySelector('.quiz'); if (qz) { const txt = qz.querySelector('.qtext').textContent; const cts = [...qz.querySelectorAll('.choice .ct')].map(b => b.textContent);
    const q = g.questions.find(x => x.question === txt && cts.every(c => x.choices.includes(c))); const btns=[...qz.querySelectorAll('.choice')];
    let t = btns[0]; if (q) t = btns.find(b => b.querySelector('.ct').textContent === q.choices[q.answer]) || t; if (q && Math.random() >= acc) { const w = btns.filter(b => b !== t); if (w.length) t = w[Math.floor(Math.random() * w.length)]; } if (!q) window.__noq=(window.__noq||[]).concat([txt.slice(0,30)]);
    t.click(); qz.querySelector('.ok').click(); return 'answer'; }
  const m=ui.querySelector('.msg'); if (m) { m.click(); return 'msg'; }
  const mm=ui.querySelector('.menu'); if (mm) { const inp=mm.querySelector('.inp'); const it=[...mm.querySelectorAll('.item')]; if (inp) { it.find(b=>b.textContent.startsWith('決定')).click(); return 'prompt'; }
    const t=(mm.querySelector('.title')||{}).textContent||''; const by=s=>it.find(b=>b.textContent.startsWith(s))||(s==='もどる'?mm.querySelector('.cancel'):undefined);
    if (t.startsWith('役場')||t.startsWith('事務所')||t.startsWith('総務部')) { (mm.querySelector('.cancel')||by('もどる')).click(); return 'office-x'; }
    if (t.includes('のこうどう') && by('とくぎ') && Math.random() < .35) { by('とくぎ').click(); return 'skill'; }
    if (t === 'とくぎ') { const k = [by('安全ゴーグル'), ...it].find(b => b && !b.disabled && !b.classList.contains('off')) || mm.querySelector('.cancel') || by('もどる'); k.click(); return 'skill2'; }
    const c = by('はじめから')||by('説明を聞く')||by('たたかう')||by('現場に入る')||by('事件の現場に入る')||by('現場へ向かう')||by('作戦会議をする')||it.find(b=>!b.classList.contains('off')&&!b.classList.contains('cancel'));
    if (c) { c.click(); return 'menu:'+t.slice(0,10); } }
  return 'idle'; }"""
import tk_content as _C
ORDER = _C.ORDER
async def main():
    async with async_playwright() as p:
        b = await p.chromium.launch(executable_path='/usr/bin/google-chrome', args=['--no-sandbox', '--use-gl=swiftshader', '--enable-webgl', '--ignore-gpu-blocklist'])
        cx = await b.new_context(viewport={'width': 390, 'height': 844}, device_scale_factor=2, is_mobile=True, has_touch=True, service_workers='block')
        await cx.add_init_script("window.setTimeout = ((st) => (f, ms, ...a) => st(f, Math.min(ms||0, 5), ...a))(window.setTimeout);")
        pg = await cx.new_page(); errs = []
        pg.on('pageerror', lambda e: errs.append('PAGEERR ' + str(e) + ' ' + (e.stack or '')[:600]))
        pg.on('console', lambda m: errs.append(m.type + ': ' + m.text) if m.type == 'error' and '404' not in m.text else None)
        await pg.goto(f'http://localhost:{PORT}/index.html'); await pg.wait_for_function('window.__game && window.__game.questions && window.__game.questions.length > 0', timeout=30000); await pg.wait_for_timeout(1500)
        cnt = {}
        async def run(n, until=None):
            for i in range(n):
                r = await pg.evaluate(STEP, ACC); cnt[r] = cnt.get(r, 0) + 1
                if until and await pg.evaluate(until): return True
                await pg.wait_for_timeout(15)
            return False
        async def call(js):
            await pg.evaluate("(js) => { const g=window.__game; window.__dd=false; g.field.busy=true; (new Function('g', 'return ' + js))(g).then(()=>{window.__dd=true; g.field.busy=false;}); }", js)
            return await run(600, "window.__dd===true")
        await run(40, "!!(window.__game.state) && !document.querySelector('#ui .msg') && !document.querySelector('#ui .menu')")
        print('opening', await pg.evaluate("window.__game.field.mapId"))
        await call("g.onEvent(g.world.maps.hq.events.find(e=>e.id==='mentor'))")
        print(cnt, errs[:5]); await pg.screenshot(path='/tmp/us_tut.png')
        print('tutorial', await pg.evaluate("JSON.stringify([window.__game.state.flags.tutorial, window.__game.state.items])"))
        towns = sys.argv[1:] or ORDER
        pre = ORDER.index(towns[0])
        await pg.evaluate("(ts) => { const g=window.__game, s=g.state; ts.forEach(t=>['1','2','3','4','boss'].forEach(k=>s.cleared[t+'-'+k]=true)); const h=s.members.hero, L=1+ts.length*3; h.lv=Math.max(h.lv,L); h.mhp=h.hp=30+h.lv*6; h.mmp=h.mp=8+h.lv*2; h.atk=9+h.lv*2; h.def=4+h.lv; if (ts.length) { s.members.haru=JSON.parse(JSON.stringify(g.world.base.haru)); const m=s.members.haru; m.lv=L; m.mhp=m.hp=26+L*5; m.atk=7+L*2; m.def=5+L; s.party=['hero','haru']; s.flags.join_haru=true; s.flags.hoan=true; ts.forEach(t=>['1','3'].forEach(k=>{ const sk=g.world.stages[t+'-'+k].skill; if (sk && !s.skills.includes(sk)) s.skills.push(sk); })); } }", ORDER[:pre])
        for T in towns:
            mid = 'hq' if T == ORDER[0] else 't' + T
            if T != ORDER[0]: await call(f"g.onEvent({{type:'exit',to:'{mid}',tx:8,ty:13}})")
            await call("g.onEvent({type:'building',id:'office',x:2,y:3,label:'事務所'})")
            print(T, 'party', await pg.evaluate("JSON.stringify(window.__game.state.party)"))
            for k in ['1', '2', '3', '4']:
                ok = await call(f"(g.healAll(), g.stage('{T}-{k}'))"); print(f'{T}-{k}', ok)
                if not ok: await pg.screenshot(path=f'/tmp/us_stuck_{T}{k}.png'); print(cnt, await pg.evaluate("document.getElementById('ui').innerText.slice(0,300)"))
            for i in range(14):
                if await pg.evaluate(f"window.__game.meter('{T}').pct") >= 80: break
                if i % 2 == 0: ok = await call(f"(g.healAll(), g.train('{T}'))")
                else:  # 町の魔物との遭遇（野外の戦い）：場面問題はその魔物のものしか出ないので、ステージ1〜4の魔物とも戦う
                    en = await pg.evaluate(f"window.__game.world.stages['{T}-{(i // 2) % 4 + 1}'].enemy")
                    ok = await call("(g.healAll(), g.battle('%s', {focusUnseen: true}))" % en)
                print('train', i, ok, await pg.evaluate(f"window.__game.meter('{T}').pct"))
                if not ok: await pg.screenshot(path=f'/tmp/us_trainstuck_{T}.png'); print(await pg.evaluate("document.getElementById('ui').innerText.slice(0,300)")); break
            await pg.screenshot(path=f'/tmp/us_{T}.png')
            ok = await call(f"(g.healAll(), g.stage('{T}-boss'))")
            print(T, 'boss', ok, await pg.evaluate(f"!!window.__game.state.cleared['{T}-boss']"), await pg.evaluate("window.__game.state.members.hero.lv"))
            if ACC < 1: await pg.evaluate(f"(() => {{ const s = window.__game.state; if (!s.cleared['{T}-boss']) {{ s.cleared['{T}-boss'] = true; (window.__lost = window.__lost || []).push('{T}'); }} }})()")   # 負けても次の町へ進めるように（負けた町は lost に記録）
        noq = await pg.evaluate('window.__noq||[]'); print('noq', noq)
        print('\n'.join(errs[:10]) or 'no errors')
        notboss = [T for T in towns if not await pg.evaluate(f"!!window.__game.state.cleared['{T}-boss']")]
        print('lost', await pg.evaluate('window.__lost||[]'))
        fail = [e for e in errs if e.startswith('PAGEERR')] + (['noq ' + str(noq)] if noq else []) + (['boss not cleared ' + ','.join(notboss)] if notboss and ACC >= 1 else [])   # ACC<1 では負けることがあるので、倒せなかったボスは失敗に数えない
        await b.close()
        if fail: print('errors', fail[:5]); raise SystemExit(1)   # ページのエラー・答えの見つからない問題・倒せなかったボスがあれば失敗
asyncio.run(main())
