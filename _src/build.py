import base64, re, os
os.chdir(os.path.dirname(os.path.abspath(__file__)))
src = open('src.html', encoding='utf-8').read()
def b64(p): return 'data:image/webp;base64,' + base64.b64encode(open(p, 'rb').read()).decode()
src = re.sub(r'\{\{IMG:(\w+)\}\}', lambda m: b64(f'img/{m.group(1)}.webp'), src)
open('index.html', 'w', encoding='utf-8').write(src)
print('index.html', os.path.getsize('index.html') // 1024, 'KB')
