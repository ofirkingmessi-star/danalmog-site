# contrast + open_page מ-d9_test.py (מסמך 17), עם התיקונים של מסמכים 19, 22 ותיקון הרוחב ב-PREP
import sys, asyncio, io, re, os, numpy as np
from PIL import Image
from playwright.async_api import async_playwright
PAGE='file://'+os.path.abspath(sys.argv[1] if len(sys.argv)>1 else 'index.html'); FONTS='fonts/node_modules/@fontsource/'
FAMS=[('Heebo','heebo',[400,700,800],['hebrew','latin']),('Tinos','tinos',[700],['hebrew','latin'])]
CSS=''.join(f"@font-face{{font-family:'{fam}';font-weight:{w};src:url(https://fonts.gstatic.com/{d}-{s}-{w}.woff2)}}\n" for fam,d,ws,subs in FAMS for w in ws for s in subs)
async def route(r):
  u=r.request.url
  if 'fonts.googleapis' in u: await r.fulfill(body=CSS,content_type='text/css')
  elif 'fonts.gstatic' in u:
    n=u.rsplit('/',1)[1]; pkg=re.split(r'-(hebrew|latin)-',n)[0]
    await r.fulfill(body=open(FONTS+pkg+'/files/'+n.replace('.woff2','-normal.woff2'),'rb').read(),content_type='font/woff2')
  else: await r.continue_()
async def open_page(b,W,H,**kw):
  ctx=await b.new_context(viewport={'width':W,'height':H},**kw); pg=await ctx.new_page(); errs=[]
  pg.on('pageerror',lambda e:errs.append(str(e))); pg.on('console',lambda m:m.type=='error' and errs.append(m.text))
  await pg.route('**/*',route); await pg.goto(PAGE)
  await pg.wait_for_timeout(1200); return ctx,pg,errs
PREP="""(sel)=>[...document.querySelectorAll(sel)].filter(e=>{const r=e.getBoundingClientRect();if(!(r.height>0&&r.bottom>0&&r.top<innerHeight)||!e.textContent.trim())return false;
 for(let x=e;x;x=x.parentElement)if(+getComputedStyle(x).opacity<.95||getComputedStyle(x).visibility==='hidden')return false;return true}).map(e=>{const r=e.getBoundingClientRect(),s=getComputedStyle(e);
 const ix=Math.min(parseFloat(s.borderTopLeftRadius)||0,r.width/4),iy=ix?Math.min(3,r.height/4):0;
 return {t:e.textContent.trim().slice(0,22),c:s.color,fs:parseFloat(s.fontSize),fw:+s.fontWeight,b:{x:Math.max(0,r.x+ix),y:Math.max(0,r.y+iy),width:Math.min(r.right-ix,innerWidth)-Math.max(0,r.x+ix),height:Math.min(r.bottom-iy,innerHeight)-Math.max(0,r.y+iy)}}})"""
def lum(a):
  a=np.asarray(a,float)/255; L=np.where(a<=.03928,a/12.92,((a+.055)/1.055)**2.4); return (L*[.2126,.7152,.0722]).sum(-1)
async def contrast(pg,sel):
  items=await pg.evaluate(PREP,sel)
  hide=await pg.add_style_tag(content='*{color:transparent!important;text-shadow:none!important;-webkit-text-fill-color:transparent!important;transition:none!important;text-decoration-color:transparent!important}')
  out=[]
  for it in items:
    if it['b']['width']<2 or it['b']['height']<2: continue
    bgl=lum(Image.open(io.BytesIO(await pg.screenshot(clip=it['b']))).convert('RGB')).ravel()
    v=[float(x) for x in re.findall(r'[\d.]+',it['c'])[:3]]; v=[x*255 for x in v] if it['c'].startswith('color(') else v
    lt=float(lum(v)); bg=np.percentile(bgl,99 if lt>.18 else 1); r=(max(lt,bg)+.05)/(min(lt,bg)+.05)
    need=3 if it['fs']>=24 or (it['fs']>=18.66 and it['fw']>=700) else 4.5
    out.append((it['t'],round(float(r),2),need,'OK' if r>=need else 'FAIL'))
  await hide.evaluate('s=>s.remove()'); return out
