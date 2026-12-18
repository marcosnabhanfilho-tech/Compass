import asyncio,json,sys,datetime
exec(open('/tmp/ghtest7.py').read().split('async def main():')[0])
async def play(pg,tag):
    for stop in range(9):
        st=await pg.evaluate("(()=>{const s=__cx.G.run&&__cx.G.run.stops[__cx.G.run.idx];return s?s.kind:'none'})()")
        if st=='map':
            m=await pg.evaluate("__cx.G.pz.mode")
            if m=='table':
                await pg.evaluate("(()=>{const pz=__cx.G.pz;['Iron','Neon','Gold'].map(n=>__cx.findGuess(n)).filter(x=>x&&x!==pz.a).slice(0,2).forEach(x=>__cx.submit(x))})()");await pg.wait_for_timeout(900);await pg.screenshot(path=f'/tmp/v10_{tag}_table.png')
            if m=='lives':
                await pg.evaluate("__cx.submit(__cx.G.pz.a)");await pg.wait_for_timeout(1200);await pg.screenshot(path=f'/tmp/v10_{tag}_lives.png');await pg.click('#nextBtn');continue
            await pg.evaluate("__cx.submit(__cx.G.pz.a)");await pg.wait_for_timeout(700);await pg.click('#nextBtn')
        elif st=='chrono':await pg.click('#lockBtn');await pg.wait_for_timeout(200);await pg.click('#nextBtn')
        elif st=='pin':
            vb=await pg.locator('#globe').bounding_box()
            for k in range(5):await pg.mouse.click(vb['x']+vb['width']*0.5,vb['y']+vb['height']*0.45);await pg.click('#pinLock');await pg.wait_for_timeout(100);await pg.click('#pinNext');await pg.wait_for_timeout(100)
            await pg.click('#nextBtn')
        elif st=='gauge':
            await pg.screenshot(path=f'/tmp/v10_{tag}_gauge.png');print('gauge q:',(await pg.text_content('#side h2'))[:90])
            for k in range(5):await pg.click('#gLock');await pg.wait_for_timeout(100);await pg.click('#gNext');await pg.wait_for_timeout(100)
            await pg.click('#nextBtn')
        elif st=='final':
            await pg.locator('#betR').fill('20');await pg.click('#betGo');await pg.wait_for_timeout(200);await pg.click('.mc button');await pg.wait_for_timeout(300);await pg.click('#nextBtn')
        await pg.wait_for_timeout(300)
        if not await pg.is_hidden('#duelScr'):return True
    return False
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox'])
        out={}
        for who,date in [('A','2026-12-15T15:00:00'),('B','2026-12-15T16:00:00')]:
            ctx=await b.new_context(viewport={'width':1280,'height':820});await ctx.route('https://rxgcgfawmqrhwzmuvcnw.supabase.co/**',handle);await ctx.route('https://**',lambda r,q:r.abort())
            await ctx.add_init_script("window.__cxDebug=1;localStorage.setItem('compass-v2',JSON.stringify({onb:1,handle:'%s'}))"%('Marcos' if who=='A' else 'Ana'))
            pg=await ctx.new_page();errs=[];pg.on('pageerror',lambda e:errs.append(str(e)))
            await pg.clock.install(time=datetime.datetime.fromisoformat(date))
            url='http://localhost:8771/index.html'+('' if who=='A' else out['link'])
            await pg.goto(url);await pg.wait_for_timeout(900)
            if who=='A':
                await pg.screenshot(path='/tmp/v10_menu.png');await pg.click('.mode[data-m=duel]');await pg.wait_for_timeout(400);await pg.click('#lvAsync')
            else:
                print('banner:',(await pg.text_content('#standing'))[:160]);await pg.click('#xGo')
            await pg.wait_for_timeout(400);ok=await play(pg,who);print(who,'finished:',ok)
            await pg.wait_for_timeout(900);await pg.screenshot(path=f'/tmp/v10_duel_{who}.png');print(who,'result:',(await pg.text_content('#duelBody'))[:260])
            if who=='A':
                await pg.evaluate("navigator.share=undefined;navigator.clipboard.writeText=t=>{window.__clip=t;return Promise.resolve()}")
                await pg.click('#dSend');await pg.wait_for_timeout(300);clip=await pg.evaluate("window.__clip");out['link']=clip[clip.index('#'):];print('link:',out['link'])
            # close buttons
            print('dMenu vis',await pg.is_visible('#dMenu'));await pg.click('#dMenu',timeout=4000);await pg.wait_for_timeout(300);await pg.evaluate("__cx.startPractice('globe')");await pg.wait_for_timeout(300);await pg.click('#setBtn',timeout=4000);await pg.wait_for_timeout(400);print('x vis',await pg.is_visible('#settings .xbtn'));await pg.wait_for_timeout(400);await pg.click('#settings .xbtn');await pg.wait_for_timeout(300)
            print(who,'X closed settings:',await pg.is_hidden('#settings'),'back in game:',await pg.is_hidden('#menu'))
            print(who,'ERR',errs);await ctx.close()
        await b.close()
asyncio.run(main())
