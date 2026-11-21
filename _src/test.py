import asyncio, d9_test as D
async def main():
  async with D.async_playwright() as p:
    b=await p.chromium.launch()
    for W,H,tag in [(390,844,'phone'),(1366,768,'desktop')]:
      ctx,pg,errs=await D.open_page(b,W,H); res=[]
      await pg.add_style_tag(content='.fl{display:none!important}.fc{box-shadow:none!important}')
      act=[]
      for i in range(4):
        await pg.evaluate(f"scrollTo(0,document.getElementById('top').offsetTop+(document.getElementById('top').offsetHeight-innerHeight)*({i}+.5)/4)");await pg.wait_for_timeout(700)
        act.append(await pg.evaluate("[...document.querySelectorAll('#list li')].findIndex(l=>l.classList.contains('on'))"))
        res+=await D.contrast(pg,'.hero :is(.id b,.id small,h1,em,.list button,.list small,.btn)')
      first=await pg.evaluate("(()=>{scrollTo(0,0);const q=s=>document.querySelector(s).getBoundingClientRect().bottom;return [q('.hero h1'),q('.ctas .btn.p'),innerHeight]})()")
      sec=[]
      for sel in ['#s1','#s1 .works','#s1 .wk:nth-child(3)','#s2','#s2 .vb','#s5','#s5 .box','footer']:
        await pg.evaluate(f"document.querySelector('{sel}').scrollIntoView({{block:'start'}})");await pg.wait_for_timeout(900)
        sec+=await D.contrast(pg,'main :is(h2,.lead,dt,dd,.letter p,.id b,.id small,.ql,.fc,.box small,.msg,.btn,.ok), footer')
      await pg.click('.fc[data-q="s"][data-v="0"]');await pg.click('.fc[data-q="g"][data-v="1"]')
      msg=await pg.evaluate("document.getElementById('msg').textContent")
      sec+=await D.contrast(pg,'#s5 :is(.fc,.msg)')
      allr=res+sec
      print(tag,'| active by scroll',act,'| first screen: h1 bottom, cta bottom, H',[round(x) for x in first])
      print(tag,'| contrast measured',len(allr),'min',min(r[1] for r in allr),'| FAIL',[r for r in allr if r[3]=='FAIL'][:8])
      print(tag,'| msg:',msg,'| link',await pg.get_attribute('#go','href'))
      print(tag,'| controls',await pg.evaluate("[...document.querySelectorAll('video[controls]')].length"),'| preload none',await pg.evaluate("[...document.querySelectorAll('.wk video')].every(v=>v.preload==='none')"),
        '| hscroll',await pg.evaluate("document.documentElement.scrollWidth>innerWidth"),'| hidden rv',await pg.evaluate("document.querySelectorAll('.rv:not(.vis)').length"),'| errors',errs)
      await ctx.close()
    ctx,pg,errs=await D.open_page(b,390,844)
    fl=[]
    for sel in ['#hero','#s1 h2','#s1 .vb','#s2 .vb','#s5 h2']:
      await pg.evaluate(f"document.querySelector('{sel}').scrollIntoView({{block:'center'}})");await pg.wait_for_timeout(500)
      fl.append(await pg.evaluate("document.getElementById('fl').classList.contains('off')"))
    print('floating hidden at [hero, works title, work video, before/after, closing]',fl);await ctx.close()
    ctx,pg,errs=await D.open_page(b,390,844,reduced_motion='reduce')
    print('reduced motion | hidden rv',await pg.evaluate("document.querySelectorAll('.rv:not(.vis)').length"),'| hero video src',repr(await pg.evaluate("document.getElementById('hv').getAttribute('src')")),'| errors',errs);await ctx.close()
    ctx,pg,errs=await D.open_page(b,390,844,java_script_enabled=False)
    print('no JS | first item visible caption',await pg.evaluate("getComputedStyle(document.querySelector('#list li small')).maxHeight"),'| works visible',await pg.is_visible('.wk'),'| closing msg',await pg.evaluate("document.getElementById('msg').textContent"));await ctx.close()
    await b.close()
asyncio.run(main())
