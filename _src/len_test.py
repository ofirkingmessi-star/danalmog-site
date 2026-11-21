import sys, asyncio, pathlib
from playwright.async_api import async_playwright
async def main(f):
    async with async_playwright() as p:
        b = await p.chromium.launch(); pg = await b.new_page(viewport={'width': 390, 'height': 844})
        await pg.goto(pathlib.Path(f).resolve().as_uri()); await pg.evaluate("document.documentElement.classList.remove('js')")
        r = await pg.evaluate("""() => [...document.querySelectorAll('main > section, main > div, footer')].map(s=>[s.id||s.tagName, Math.round(s.getBoundingClientRect().height), +(s.getBoundingClientRect().height/innerHeight).toFixed(1), s.querySelectorAll('img,video').length])""")
        for x in r: print(('⚠️ ' if x[2]>3 or x[3]>9 else '   ')+str(x))
        await b.close()
asyncio.run(main(sys.argv[1]))
