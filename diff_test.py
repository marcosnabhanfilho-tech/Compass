import asyncio,datetime
exec(open('/tmp/ghtest7.py').read().split('async def main():')[0])
async def answers(b,port):
    out=[]
    for d in range(60):
        day=(datetime.date(2026,12,19)+datetime.timedelta(d)).isoformat()
        ctx=await b.new_context();await ctx.route('https://rxgcgfawmqrhwzmuvcnw.supabase.co/**',handle);await ctx.route('https://**',lambda r,q:r.abort())
        await ctx.add_init_script("window.__cxDebug=1;localStorage.setItem('compass-v2',JSON.stringify({onb:1,handle:'Marcos'}))")
        pg=await ctx.new_page();await pg.clock.install(time=day+'T12:00:00')
        await pg.goto(f'http://localhost:{port}/index.html',wait_until='domcontentloaded');await pg.wait_for_function("window.__cx")
        out.append(await pg.evaluate("['globe','melody','lives','table'].map(m=>__cx.V13().dailyAnswer(m).n)"));await ctx.close()
    return out
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox'])
        A=await answers(b,8773);B=await answers(b,8771)
        diff=[(i,a,c) for i,(a,c) in enumerate(zip(A,B)) if a!=c]
        print('GREEN' if not diff else 'RED',diff[:5]);print('sample',B[:3]);await b.close()
asyncio.run(main())
