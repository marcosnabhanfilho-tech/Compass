import asyncio
exec(open('/tmp/ghtest7.py').read().split('async def main():')[0])
T=r"""(()=>{const S=__cx.SCHED;if(!S)return['SCHED seam missing'];const F=[],V=__cx.V13(),HARD=V.HARD;
 const dowOf=n=>{const d=new Date('2026-11-24T12:00:00');d.setDate(d.getDate()+n-1);return d.getDay()};
 const last={lives:{},table:{},theme:{},pin:{}};let br=0,tot=0;
 for(let n=26;n<=390;n++){const a=S.forDay(n),b=S.forDay(n);
  if(JSON.stringify([a.lives,a.table,a.theme,a.pins])!==JSON.stringify([b.lives,b.table,b.theme,b.pins]))F.push('nondeterministic '+n);
  const dw=dowOf(n);if(HARD.has(a.lives)&&dw>=1&&dw<=3)F.push(`hard on weekday ${n} ${a.lives}`);
  for(const [k,v,win] of [['lives',a.lives,80],['table',a.table,45],['theme',a.theme,20]]){if(last[k][v]!==undefined&&n-last[k][v]<win)F.push(`${k} repeat ${v} after ${n-last[k][v]}d`);last[k][v]=n}
  if(new Set(a.pins.map(p=>p.cat)).size!==5)F.push('pin cats '+n);
  for(const p of a.pins){tot++;if(p.id==='E08'||p.id==='E09')br++;if(last.pin[p.id]!==undefined&&n-last.pin[p.id]<14)F.push(`pin repeat ${p.id} after ${n-last.pin[p.id]}d`);last.pin[p.id]=n}}
 if(br/tot>0.02)F.push('brazil pins '+(br/tot).toFixed(3));
 const t=S.forDay(S.today);if(t.lives!==V.dailyAnswer('lives').n)F.push('today lives mismatch');if(t.table!==V.dailyAnswer('table').s)F.push('today table mismatch');
 return F})()"""
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox'])
        ctx=await b.new_context();await ctx.route('https://rxgcgfawmqrhwzmuvcnw.supabase.co/**',handle);await ctx.route('https://**',lambda r,q:r.abort())
        await ctx.add_init_script("window.__cxDebug=1;localStorage.setItem('compass-v2',JSON.stringify({onb:1,handle:'Marcos'}))")
        pg=await ctx.new_page();await pg.clock.install(time='2026-12-20T15:00:00');await pg.clock.resume()
        await pg.goto('http://localhost:8771/index.html');await pg.wait_for_timeout(700)
        F=await pg.evaluate(T);print('RED' if F else 'GREEN',len(F));import collections;print(collections.Counter(f.split(' ')[0]+' '+f.split(' ')[1] for f in F));print('\n'.join([f for f in F if not f.startswith('pin')][:12]));await b.close()
asyncio.run(main())
