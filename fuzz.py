import asyncio,json,sys,datetime
exec(open('/tmp/ghtest7.py').read().split('async def main():')[0])
DAYS=[(datetime.date(2026,12,18)+datetime.timedelta(d)).isoformat() for d in range(int(sys.argv[1]) if len(sys.argv)>1 else 14)]
CHECK=r"""(()=>{const V=__cx.V13(),F=[];const G=__cx.G;
 // invariants on content
 const people=V.people;for(const p of people){if(!V.featOf(V.countryOf(p.place)))F.push('nofeat:'+p.n);if(!(p.b<p.d))F.push('years:'+p.n);if(isNaN(p.lat)||isNaN(p.lon))F.push('ll:'+p.n);
   const c=V.cluesFor('lives',p);if(c.length!==5||c.some(x=>!x[1]||String(x[1]).includes('undefined')))F.push('lclue:'+p.n+JSON.stringify(c))}
 for(const e of V.CORE_EL){const c=V.cluesFor('table',e);if(c.some(x=>!x[1]||String(x[1]).includes('undefined')))F.push('tclue:'+e.s)}
 for(const t of V.CHT){if(t.cards.length!==5)F.push('cht5:'+t.theme);if(t.cards.filter(c=>c.anchor).length!==1)F.push('anchor:'+t.theme);const ys=t.cards.map(c=>c.y);if(new Set(ys).size!==5)F.push('dupyear:'+t.theme)}
 for(const q of V.PINQ){if(Math.abs(q.lat)>90||Math.abs(q.lon)>180||isNaN(q.lat))F.push('pinll:'+q.id)}
 return F})()"""
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox'])
        allF=[];seen={}
        for i,day in enumerate(DAYS):
            ctx=await b.new_context(viewport={'width':1280,'height':820});await ctx.route('https://rxgcgfawmqrhwzmuvcnw.supabase.co/**',handle);await ctx.route('https://**',lambda r,q:r.abort())
            await ctx.add_init_script("window.__cxDebug=1;localStorage.setItem('compass-v2',JSON.stringify({onb:1,handle:'Marcos'}))")
            pg=await ctx.new_page();errs=[];pg.on('pageerror',lambda e:errs.append(str(e)))
            await pg.clock.install(time=day+'T15:00:00');await pg.clock.resume()
            await pg.goto('http://localhost:8771/index.html');await pg.wait_for_timeout(700)
            if i==0:
                F=await pg.evaluate(CHECK);print('content invariants:',F[:30],len(F))
            await pg.evaluate("__cx.startDaily()");await pg.wait_for_timeout(300)
            sig=[]
            for k in range(10):
                st=await pg.evaluate("(()=>{const r=__cx.G.run,pz=__cx.G.pz;return {idx:r.idx,n:r.stops.length,m:pz&&pz.mode,a:pz&&pz.a&&pz.a.n,items:pz&&pz.items&&pz.items.map(x=>x.prompt).join(';'),theme:pz&&pz.cards&&pz.cards.theme,q:pz&&pz.q&&pz.q[0]}})()")
                sig.append(st);m=st['m']
                if m in('globe','lives','table','melody'):
                    await pg.evaluate("(()=>{const pz=__cx.G.pz;['France','Japan','Gold','Neon','Mozart'].map(n=>__cx.findGuess(n)).filter(x=>x&&x!==pz.a).slice(0,1).forEach(x=>__cx.submit(x));__cx.submit(pz.a)})()")
                elif m=='chrono': await pg.click('#lockBtn')
                elif m=='pin':
                    for j in range(5):
                        await pg.evaluate("(()=>{const pz=__cx.G.pz,t=pz.items[pz.i];pz.pin={lat:t.lat+2,lon:t.lon+2}})()");await pg.evaluate("document.getElementById('pinLock').disabled=false");await pg.click('#pinLock');await pg.wait_for_timeout(60);await pg.click('#pinNext');await pg.wait_for_timeout(60)
                elif m=='gauge':
                    for j in range(5):await pg.click('#gLock');await pg.wait_for_timeout(60);await pg.click('#gNext');await pg.wait_for_timeout(60)
                elif m=='final':await pg.click('#betGo');await pg.click('.mc button')
                elif m=='echo':
                    for j in range(6):
                        bt=await pg.query_selector('.mc button:not([disabled])')
                        if not bt:break
                        await bt.click();await pg.wait_for_timeout(80);nb=await pg.query_selector('#eNext') or await pg.query_selector('#qNext')
                        if nb and await nb.is_visible():await nb.click();await pg.wait_for_timeout(80)
                else: allF.append(f'{day}: unknown stop {m}');break
                await pg.wait_for_timeout(200)
                side=await pg.inner_text('#side') if await pg.is_visible('#side') else ''
                if 'undefined' in side or 'NaN' in side: allF.append(f'{day} {m}: bad text '+side[:200])
                nb=await pg.query_selector('#nextBtn')
                if nb and await nb.is_visible(): await nb.click();await pg.wait_for_timeout(300)
                if await pg.is_visible('#final'):break
            fin=await pg.is_visible('#final');ftxt=await pg.inner_text('#final') if fin else ''
            if not fin: allF.append(f'{day}: daily did not finish; last {sig[-1]}')
            if 'undefined' in ftxt or 'NaN' in ftxt: allF.append(f'{day}: final bad text')
            print(day,'stops',[s['m'] for s in sig],'| lives/el:',[s['a'] for s in sig if s['m'] in('lives','table','globe')],'| theme:',[s['theme'] for s in sig if s['theme']],'| errs',errs)
            for e in errs: allF.append(f'{day}: {e}')
            # determinism: reload and check first stop is same
            await ctx.close()
        print('FAILURES',len(allF));[print(' -',f) for f in allF[:40]]
        await b.close()
asyncio.run(main())
