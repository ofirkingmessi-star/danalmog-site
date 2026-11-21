import asyncio, d9_test as D
async def main():
  async with D.async_playwright() as p:
    b=await p.chromium.launch()
    for W,H,tag in [(390,844,'phone'),(1366,768,'desktop')]:
      ctx,pg,errs=await D.open_page(b,W,H);vis=[];hits=[]
      for sel in ['#hero','#s1 .wk','#s2 .vb','#s5 .note','#s5 .fb','footer']:
        await pg.evaluate(f"document.querySelector('{sel}').scrollIntoView({{block:'center'}})");await pg.wait_for_timeout(500)
        vis.append(await pg.is_visible('.side'))
        # האם הכפתור מכסה טקסט או כפתור אחר
        hits.append(await pg.evaluate("(()=>{const r=document.querySelector('.side').getBoundingClientRect(),s=document.querySelector('.side');s.style.visibility='hidden';const o=[];for(let y=r.top+4;y<r.bottom;y+=12){const e=document.elementFromPoint(r.left+r.width/2,y);if(e&&e.closest('button,a,p,h1,h2,dd,dt,li,small,b'))o.push(e.tagName+':'+(e.textContent||'').trim().slice(0,12))}s.style.visibility='';return [...new Set(o)]})()"))
      cr=await D.contrast(pg,'.side span')
      if tag=='phone':
        await pg.evaluate("scrollTo(0,0)");await pg.wait_for_timeout(500);await pg.screenshot(path='side_phone.png')
      print(tag,'visible',vis,'| href',await pg.get_attribute('.side','href'),'| contrast',cr,'| covers',hits,'| errors',errs)
      await ctx.close()
    await b.close()
asyncio.run(main())
