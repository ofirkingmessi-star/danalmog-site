import asyncio, d9_test as D
async def main():
  async with D.async_playwright() as p:
    b=await p.chromium.launch()
    for W,H,tag in [(390,844,'phone'),(1366,768,'desktop')]:
      ctx,pg,errs=await D.open_page(b,W,H)
      await pg.add_style_tag(content='.fl{display:none!important}.fc{box-shadow:none!important}');res=[]
      for sel in ['#s5','#s5 .note','#s5 .sign','#s5 .fb']:
        await pg.evaluate(f"document.querySelector('{sel}').scrollIntoView({{block:'start'}})");await pg.wait_for_timeout(900)
        res+=await D.contrast(pg,'#s5 :is(h2,p,b,small,.fc,.msg,.btn)')
      await pg.evaluate("document.querySelector('#s5').scrollIntoView({block:'start'})");await pg.wait_for_timeout(600)
      await pg.screenshot(path=f'end_{tag}.png',full_page=False)
      print(tag,'measured',len(res),'min',min(r[1] for r in res),'FAIL',[r for r in res if r[3]=='FAIL'],'hscroll',await pg.evaluate("document.documentElement.scrollWidth>innerWidth"),'errors',errs)
      await ctx.close()
    await b.close()
asyncio.run(main())
