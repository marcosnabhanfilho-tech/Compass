import asyncio,json,sys
exec(open('/tmp/ghtest7.py').read().split('async def main():')[0])
DAY=sys.argv[1] if len(sys.argv)>1 else '2026-12-18'
DB['daily'].append({'name':'Pedro','day':DAY,'score':150,'max_score':430,'grades':'CDBCF·','rank':'Navigator'})
DB['daily'][0]['day']=DAY;import time
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox'])
        ctx=await b.new_context(viewport={'width':1280,'height':820});await ctx.route('https://rxgcgfawmqrhwzmuvcnw.supabase.co/**',handle);await ctx.route('https://**',lambda r,q:r.abort())
        await ctx.add_init_script("window.__cxDebug=1;if(!localStorage.getItem('compass-v2'))localStorage.setItem('compass-v2',JSON.stringify({onb:1}))")
        pg=await ctx.new_page();errs=[];pg.on('pageerror',lambda e:errs.append(str(e)))
        await pg.clock.install(time=DAY+'T15:00:00');await pg.clock.resume()
        await pg.goto('http://localhost:8771/index.html');await pg.wait_for_timeout(900)
        r=await pg.evaluate("""(()=>{const V=__cx.V13();const out={};
          out.people=V.people.length;out.fame=V.people.filter(p=>p.fame).length;
          out.noFeat=[...new Set(V.people.map(p=>V.countryOf(p.place)).filter(c=>!V.featOf(c)))];
          out.noPct=V.countries.map(c=>c.n).filter(n=>V.cpct(n)==null);
          out.pin=V.PINQ.length;out.cht=V.CHT.length;out.elx=Object.keys(V.ELX).length;out.core=V.CORE_EL.length;
          out.missingEl=Object.keys(V.ELX).filter(s=>!V.elements.find(e=>e.s===s));
          out.trivBR=V.TRIV.filter(t=>/Brazil|Brasil|Rio |Amazon|Portuguese|Pedro|Villa-Lobos|Pel[eé]/.test(t.join(' '))).map(t=>t[0]);out.triv=V.TRIV.length;
          out.dl=V.dailyAnswer('lives').n;out.dt=V.dailyAnswer('table').s;
          out.pins=V.pinSet(V.rngFrom(7)).map(x=>x.prompt+' | '+x.hint);
          const c=V.chronoSet(123,true);out.chrono=c.theme+': '+c.map(x=>(x.anchor?'*':'')+x.n).join(' / ');
          out.lclues=V.cluesFor('lives',V.people.find(p=>p.n==='Carl Friedrich Gauss'));
          out.tclues=V.cluesFor('table',V.elements.find(e=>e.s==='Nd'));
          out.dupes=V.people.map(p=>p.n).filter((n,i,a)=>a.indexOf(n)!==i);
          return out})()""")
        for k,v in r.items():print(k,':',v)
        await pg.fill('#nIn','Marcos');await pg.click('#nSave');await pg.wait_for_timeout(600)
        # daily run
        await pg.evaluate("__cx.startDaily()");await pg.wait_for_timeout(500)
        stops=await pg.evaluate("__cx.G.run.stops.map(s=>s.kind+':'+(s.m||''))");print('stops',stops)
        for i in range(len(stops)):
            k=await pg.evaluate("__cx.G.pz&&__cx.G.pz.mode");
            side=(await pg.inner_text('#side'))[:200].replace('\n',' | ');print('STOP',i,k,'::',side)
            if k in('globe','lives','table','melody'):
                await pg.evaluate("__cx.submit(__cx.G.pz.a)");await pg.wait_for_timeout(300);print('  reveal:',(await pg.inner_text('#side'))[:420].replace('\n',' | '))
            elif k=='chrono': await pg.click('#lockBtn')
            elif k=='pin':
                for j in range(5):
                    await pg.evaluate("(()=>{const pz=__cx.G.pz,t=pz.items[pz.i];pz.pin={lat:t.lat+.3,lon:t.lon}})()")
                    await pg.evaluate("document.getElementById('pinLock').disabled=false");btn=await pg.query_selector('#pinLock')
                    if not btn: print('no pin button', (await pg.inner_html('#side'))[:300]);break
                    await btn.click();await pg.wait_for_timeout(200)
                    print('  pin:',(await pg.inner_text('#side'))[:300].replace('\n',' | '))
                    nb=await pg.query_selector('#pinNext')
                    if nb: await nb.click();await pg.wait_for_timeout(200)
            elif k=='gauge':
                for j in range(5):
                    await pg.click('#gLock');await pg.wait_for_timeout(200)
                    if j==0: print('  gauge:',(await pg.inner_text('#side'))[:160].replace('\n',' | '))
                    nb=await pg.query_selector('#gNext')
                    if nb and await nb.is_visible(): await nb.click();await pg.wait_for_timeout(200)
            elif k=='final':
                await pg.click('#betGo');await pg.wait_for_timeout(200);await pg.click('.mc button');await pg.wait_for_timeout(300)
                print('  final:',(await pg.inner_text('#side'))[:200].replace('\n',' | '))
            else: print('?',k);break
            await pg.wait_for_timeout(300)
            nb=await pg.query_selector('#nextBtn')
            if nb: await nb.click();await pg.wait_for_timeout(400)
        await pg.wait_for_timeout(1500);await pg.screenshot(path='/tmp/v14.png',full_page=True);print('FINAL:',(await pg.inner_text('#final'))[:1500].replace('\n',' | '))
        print('ERR',errs);await b.close()
asyncio.run(main())
