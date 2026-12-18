import asyncio,json,datetime
from playwright.async_api import async_playwright
WIKI=[];today=datetime.date.today().isoformat()
DB={'players':[{'name':'Ana','xp':900,'level':4,'storm_best':22,'streak':3,'medals':6},{'name':'Pedro','xp':300,'level':3,'storm_best':12,'streak':1,'medals':2}],
    'daily':[{'name':'Ana','day':today,'score':288,'max_score':430,'grades':'ABSA✓','rank':'Cartographer'}],'owners':{'ana':'x','pedro':'y'},'modes':[{'name':'Ana','mode':'storm','score':22},{'name':'Pedro','mode':'globe','score':14}],'calls':[]}
async def handle(route,req):
    url=req.url;DB['calls'].append(url.split('/rest/v1/')[1][:40])
    h={'Access-Control-Allow-Origin':'*','Access-Control-Allow-Headers':'*','content-type':'application/json'}
    if req.method=='OPTIONS':return await route.fulfill(status=204,headers=h)
    if 'rpc/claim_name' in url:
        b=json.loads(req.post_data);k=b['p_name'].lower()
        if k in DB['owners'] and DB['owners'][k]!=b['p_token']:return await route.fulfill(status=200,headers=h,body='false')
        if k not in DB['owners']:DB['owners'][k]=b['p_token'];DB['players'].append({'name':b['p_name'],'xp':0,'level':1,'storm_best':0,'streak':0,'medals':0})
        return await route.fulfill(status=200,headers=h,body='true')
    if 'rpc/submit_day' in url:
        b=json.loads(req.post_data);DB['daily'].append({'name':b['p_name'],'day':b['p_day'],'score':b['p_score'],'max_score':b['p_max'],'grades':b['p_grades'],'rank':b['p_rank']});return await route.fulfill(status=200,headers=h,body='true')
    if 'rpc/update_player' in url:
        b=json.loads(req.post_data)
        for p in DB['players']:
            if p['name'].lower()==b['p_name'].lower():p.update(xp=b['p_xp'],level=b['p_level'],storm_best=max(p['storm_best'],b['p_storm']),streak=b['p_streak'],medals=b['p_medals'])
        return await route.fulfill(status=200,headers=h,body='true')
    if 'rpc/submit_mode' in url:
        b=json.loads(req.post_data);DB['modes'].append({'name':b['p_name'],'mode':b['p_mode'],'score':b['p_score']});return await route.fulfill(status=200,headers=h,body='true')
    if 'mode_scores?' in url:return await route.fulfill(status=200,headers=h,body=json.dumps(DB['modes']))
    if 'players?' in url:return await route.fulfill(status=200,headers=h,body=json.dumps(DB['players']))
    if 'daily_scores?' in url:return await route.fulfill(status=200,headers=h,body=json.dumps(DB['daily']))
    await route.fulfill(status=404,headers=h,body='{}')
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist'])
        ctx=await b.new_context(viewport={'width':1280,'height':800})
        await ctx.route('https://rxgcgfawmqrhwzmuvcnw.supabase.co/**',handle)
        async def wiki(route,req):
            t=req.url.split('/summary/')[1]
            body={'type':'standard','title':t,'thumbnail':{'source':'https://upload.wikimedia.org/wikipedia/commons/thumb/a/ab/X.jpg/320px-X.jpg','width':320,'height':400},'originalimage':{'source':'https://upload.wikimedia.org/wikipedia/commons/a/ab/X.jpg','width':1200,'height':1500},'content_urls':{'desktop':{'page':'https://en.wikipedia.org/wiki/'+t}}}
            WIKI.append(t);await route.fulfill(status=200,headers={'Access-Control-Allow-Origin':'*','content-type':'application/json'},body=json.dumps(body))
        async def img(route,req):await route.fulfill(status=200,headers={'Access-Control-Allow-Origin':'*','content-type':'image/jpeg'},body=open('/tmp/pv_earth-blue-marble.jpg','rb').read())
        await ctx.route('https://en.wikipedia.org/**',wiki);await ctx.route('https://upload.wikimedia.org/**',img);await ctx.route('https://fonts.googleapis.com/**',lambda r,q:r.abort())
        await ctx.add_init_script("window.__cxDebug=1")
        pg=await ctx.new_page();errs=[];pg.on('pageerror',lambda e:errs.append(str(e)));pg.on('console',lambda m:errs.append(m.text) if m.type=='error' else None)
        await pg.goto('http://localhost:8765/index.html');await pg.wait_for_timeout(1200)
        await pg.screenshot(path='/tmp/v7_intro.png')
        for k in range(3):await pg.click('#iNext');await pg.wait_for_timeout(350)
        await pg.fill('#nIn','ana');await pg.click('#nSave');await pg.wait_for_timeout(500)
        print('taken -> box still visible:',await pg.is_visible('#nameBox'))
        await pg.fill('#nIn','Marcos');await pg.click('#nSave');await pg.wait_for_timeout(600)
        print('claimed -> box hidden:',not await pg.is_visible('#nameBox'))
        await pg.wait_for_timeout(800);await pg.screenshot(path='/tmp/v7_menu.png')
        await pg.evaluate("__cx.startDaily()");await pg.wait_for_timeout(300)
        vb=await pg.locator('#globe').bounding_box()
        for stop in range(9):
            st=await pg.evaluate("(()=>{const s=__cx.G.run&&__cx.G.run.stops[__cx.G.run.idx];return s?s.kind:'none'})()")
            if st=='map':
                m=await pg.evaluate("__cx.G.pz.mode")
                if m=='globe':
                    await pg.evaluate("(()=>{const pz=__cx.G.pz;const L=['France','Japan','Brazil','Kenya'].map(n=>__cx.findGuess(n)).filter(x=>x&&x!==pz.a).slice(0,2);L.forEach(x=>__cx.submit(x))})()");await pg.wait_for_timeout(1800);await pg.screenshot(path='/tmp/v7_globe.png')
                await pg.evaluate("__cx.submit(__cx.G.pz.a)");await pg.wait_for_timeout(1600);await pg.screenshot(path=f'/tmp/v7_reveal_{m}.png');await pg.click('#nextBtn')
            elif st=='chrono':await pg.click('#lockBtn');await pg.wait_for_timeout(200);await pg.click('#nextBtn')
            elif st=='pin':
                vb=await pg.locator('#globe').bounding_box()
                for k in range(5):await pg.mouse.click(vb['x']+vb['width']*0.5,vb['y']+vb['height']*0.45);await pg.click('#pinLock');await pg.wait_for_timeout(120);await pg.click('#pinNext');await pg.wait_for_timeout(120)
                await pg.click('#nextBtn')
            elif st=='final':
                await pg.locator('#betR').fill('30');await pg.click('#betGo');await pg.wait_for_timeout(200);await pg.screenshot(path='/tmp/gh_finale.png');await pg.click('.mc button');await pg.wait_for_timeout(300);await pg.click('#nextBtn')
            elif st=='echo':
                await pg.click('.mc button');await pg.wait_for_timeout(200);await pg.click('#nextBtn')
            elif st=='gauge':
                for k in range(5):await pg.click('#gLock');await pg.wait_for_timeout(120);await pg.click('#gNext');await pg.wait_for_timeout(120)
                await pg.click('#nextBtn')
            await pg.wait_for_timeout(300)
            if not await pg.is_hidden('#final'):break
        await pg.wait_for_timeout(2500);await pg.screenshot(path='/tmp/v7_final.png')
        async with pg.expect_download() as dl:
            await pg.click('#cardBtn')
        d=await dl.value;await d.save_as('/tmp/v7_card.png');print('card saved')
        await pg.wait_for_timeout(1500);await pg.evaluate("document.querySelector('#fStand').scrollIntoView()");await pg.screenshot(path='/tmp/v7_stand.png')
        print('stand:',(await pg.text_content('#fStand'))[:300])
        print('vs:',await pg.text_content('#fVs'))
        await pg.click('#fBoard');await pg.wait_for_timeout(800);await pg.screenshot(path='/tmp/v7_board.png')
        await pg.click('#bTabs button[data-t="modes"]');await pg.wait_for_timeout(300);await pg.select_option('#bMode','globe');await pg.wait_for_timeout(300);await pg.screenshot(path='/tmp/gh_modes.png')
        await pg.evaluate("__cx.startStorm()");await pg.wait_for_timeout(400)
        for k in range(4):await pg.click('#sOpts button');await pg.wait_for_timeout(1500)
        await pg.evaluate("__cx.forceStormEnd()");await pg.wait_for_timeout(1500);await pg.screenshot(path='/tmp/v7_storm.png');print('duel:',await pg.text_content('#sDuel'));print('MUT',await pg.evaluate("new Promise(r=>{let n=0;const o=new MutationObserver(m=>n+=m.length);o.observe(document.getElementById('sBoard'),{childList:true,subtree:true});setTimeout(()=>{o.disconnect();r(n+' '+new Error().stack)},2000)})"));print('ROWS',await pg.evaluate("[...document.querySelectorAll('#sBoard .lbr')].map(e=>getComputedStyle(e).opacity+'/'+e.getAnimations().map(a=>a.playState+':'+a.effect.getTiming().delay+':'+a.currentTime).join(','))"))
        await pg.evaluate("__cx.startPractice('chrono')");await pg.wait_for_timeout(300);await pg.click('#lockBtn');await pg.wait_for_timeout(1200);await pg.screenshot(path='/tmp/v7_chrono.png')
        await pg.evaluate("__cx.startPractice('melody')");await pg.wait_for_timeout(300);await pg.evaluate("__cx.submit(__cx.G.pz.a)");await pg.wait_for_timeout(1500);await pg.screenshot(path='/tmp/v7_melody.png')
        await pg.click('#setBtn');await pg.click('#settings .seg[data-k=motion] button[data-v=calm]');await pg.click('#setBack');await pg.wait_for_timeout(200)
        await pg.evaluate("__cx.startPractice('gauge')");await pg.wait_for_timeout(300);await pg.click('#gLock');await pg.wait_for_timeout(300);await pg.screenshot(path='/tmp/v7_gauge_calm.png')
        print('modes posted:',[m for m in DB['modes'] if m['name']=='Marcos'])
        print('share:',await pg.text_content('#fShare'))
        print('posted:',[d for d in DB['daily'] if d['name']=='Marcos'])
        print('players:',[x for x in DB['players'] if x['name']=='Marcos'])
        print('calls:',sorted(set(DB['calls'])))
        print('wiki',WIKI);print('gl',await pg.evaluate('[!!document.querySelector("#globeGL").getContext]'));print('ERR',errs);await b.close()
asyncio.run(main())
