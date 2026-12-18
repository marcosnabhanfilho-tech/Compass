import asyncio
exec(open('/tmp/ghtest7.py').read().split('async def main():')[0])
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox'])
        ctx=await b.new_context();await ctx.route('https://rxgcgfawmqrhwzmuvcnw.supabase.co/**',handle);await ctx.route('https://**',lambda r,q:r.abort())
        await ctx.add_init_script("window.__cxDebug=1;localStorage.setItem('compass-v2',JSON.stringify({onb:1,handle:'Marcos'}))")
        pg=await ctx.new_page();await pg.goto('http://localhost:8771/index.html');await pg.wait_for_timeout(700)
        # seam: the Gauge round a player is dealt (gaugeSet via practice), observed through its prompts
        bad=await pg.evaluate("""(()=>{const hits=new Set();for(let s=0;s<400;s++){__cx.startPractice('gauge');for(const it of __cx.G.pz.qs){const t=it.prompt+' '+(it.fact||'');if(/^In what year/.test(it.prompt)&&/Bras[ií]lia|Christ the Redeemer|Brazil|Tiradentes|Cabral/.test(t))hits.add(it.prompt)}}return[...hits]})()""")
        print('RED' if bad else 'GREEN',bad);await b.close()
asyncio.run(main())
