import asyncio,json,sys
exec(open('/tmp/ghtest7.py').read().split('async def main():')[0])
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox'])
        ctx=await b.new_context(viewport={'width':1280,'height':820});await ctx.route('https://rxgcgfawmqrhwzmuvcnw.supabase.co/**',handle);await ctx.route('https://**',lambda r,q:r.abort())
        await ctx.add_init_script("window.__cxDebug=1;if(!localStorage.getItem('compass-v2'))localStorage.setItem('compass-v2',JSON.stringify({onb:1}))")
        pg=await ctx.new_page();errs=[];pg.on('pageerror',lambda e:errs.append(str(e)))
        await pg.goto('http://localhost:8771/index.html');await pg.wait_for_timeout(800)
        await pg.fill('#nIn','Marcos');await pg.click('#nSave');await pg.wait_for_timeout(600)
        await pg.click('.mode[data-m=globe]');await pg.wait_for_timeout(300)
        names=[]
        for k in range(5):
            names.append(await pg.evaluate("__cx.G.pz.a.n"))
            if k%2: await pg.evaluate("(()=>{const pz=__cx.G.pz;['France','Japan'].map(n=>__cx.findGuess(n)).filter(x=>x&&x!==pz.a).forEach(x=>__cx.submit(x))})()")
            await pg.evaluate("__cx.submit(__cx.G.pz.a)");await pg.wait_for_timeout(300)
            print('btn:',await pg.text_content('#nextBtn'),'| hud:',await pg.text_content('#trail'))
            await pg.click('#nextBtn');await pg.wait_for_timeout(300)
        print('unique answers:',len(set(names))==5)
        await pg.wait_for_timeout(2500);await pg.screenshot(path='/tmp/set_globe.png')
        print('result:',(await pg.text_content('#setBody'))[:300])
        await pg.click('#setAgain');await pg.wait_for_timeout(300);print('new set hud:',await pg.text_content('#trail'),'total',await pg.evaluate("__cx.G.run.total"))
        await pg.click('#menuBtn');await pg.wait_for_timeout(300);await pg.click('.mode[data-m=chrono]');await pg.wait_for_timeout(300)
        for k in range(3):await pg.click('#lockBtn');await pg.wait_for_timeout(200);await pg.click('#nextBtn');await pg.wait_for_timeout(300)
        print('chrono result:',(await pg.text_content('#setBody'))[:160])
        await pg.click('#setScr .xbtn');await pg.wait_for_timeout(300);print('X -> menu:',not await pg.is_hidden('#menu'))
        print('posted:',[m for m in DB['modes'] if m['name']=='Marcos'])
        print('ERR',errs);await b.close()
asyncio.run(main())
