import asyncio
from playwright.async_api import async_playwright
async def play_round(pg,tag,correct):
    k=await pg.evaluate("(()=>{const R=__cx.LV.rounds[__cx.LV.i];return R?R.k:null})()")
    if k=='t':
        i=await pg.evaluate("(()=>{const R=__cx.LV.rounds[__cx.LV.i];return R.opts.indexOf(R.q[1])})()")
        if not correct:i=(i+1)%4
        await pg.click(f'#side .mc button[data-i="{i}"]')
    elif k=='m':
        if correct:await pg.evaluate("__cx.submit(__cx.G.pz.a)")
        else:
            await pg.evaluate("(()=>{const pz=__cx.G.pz;const P=['France','Japan','Kenya','Peru','Chile','Spain','Italy','Iron','Neon','Gold','Zinc','Lead','Tin','Copper','Isaac Newton','Plato','Socrates','Aristotle','Galileo Galilei','Marie Curie','Dante Alighieri','Für Elise','Canon in D','Symphony No. 5','Eine kleine Nachtmusik','Moonlight Sonata','Ode to Joy','Morning Mood (Peer Gynt)'].map(n=>__cx.findGuess(n)).filter(x=>x&&x!==pz.a).slice(0,8);P.forEach(x=>__cx.submit(x))})()")
    return k
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox'])
        ctx=await b.new_context(viewport={'width':1280,'height':820});await ctx.route('https://**',lambda r,q:r.abort())
        await ctx.add_init_script("window.__cxDebug=1;if(!localStorage.getItem('compass-v2'))localStorage.setItem('compass-v2',JSON.stringify({onb:1,handle:'Marcos'}))")
        A=await ctx.new_page();B=await ctx.new_page();errs=[]
        for pg in (A,B):pg.on('pageerror',lambda e:errs.append(str(e)))
        await A.goto('http://localhost:8772/index.html');await A.wait_for_timeout(700)
        await A.click('.mode[data-m=duel]');await A.wait_for_timeout(300);await A.click('#lvCreate');await A.wait_for_timeout(500)
        code=await A.text_content('.lvcode');print('code',code,'status:',await A.text_content('#lvStatus'))
        await A.screenshot(path='/tmp/live_lobby.png')
        await B.goto('http://localhost:8772/index.html#live='+code);await B.wait_for_timeout(600)
        await A.wait_for_timeout(3200)
        print('A phase',await A.evaluate("__cx.LV.phase"),'B phase',await B.evaluate("__cx.LV.phase"),'same rounds:',await A.evaluate("JSON.stringify(__cx.LV.rounds.map(r=>r.k+(r.m||'')+(r.a?r.a.n:r.q[0])))")==await B.evaluate("JSON.stringify(__cx.LV.rounds.map(r=>r.k+(r.m||'')+(r.a?r.a.n:r.q[0])))"))
        for r in range(6):
            await A.wait_for_function(f"__cx.LV.phase==='round'&&__cx.LV.i==={r}",timeout=20000);await B.wait_for_function(f"__cx.LV.phase==='round'&&__cx.LV.i==={r}",timeout=20000)
            ka=await play_round(A,'A',True);await A.wait_for_timeout(400)
            if r==1:await A.screenshot(path='/tmp/live_round_map.png')
            if r==0:await A.screenshot(path='/tmp/live_trivia.png')
            kb=await play_round(B,'B',r%2==0)
            await A.wait_for_timeout(700)
            if r==2:await A.screenshot(path='/tmp/live_sum.png')
            print('round',r,ka,'A',await A.evaluate("__cx.LV.myT"),'B',await B.evaluate("__cx.LV.myT"))
        await A.wait_for_function("__cx.LV.phase==='over'",timeout=15000);await B.wait_for_function("__cx.LV.phase==='over'",timeout=15000);await A.wait_for_timeout(600)
        print('A over:',(await A.text_content('#liveBody'))[:120]);print('B over:',(await B.text_content('#liveBody'))[:120])
        await A.screenshot(path='/tmp/live_over.png')
        await A.click('#lvRe');await A.wait_for_timeout(3500);print('rematch A',await A.evaluate("__cx.LV.phase"),'B',await B.evaluate("__cx.LV.phase"))
        await B.click('#lvLeave');await A.wait_for_timeout(800);print('after B leaves, A:',await A.evaluate("__cx.LV.phase"))
        print('ERR',errs);await b.close()
asyncio.run(main())
