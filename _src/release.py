# בונה את הזיפ הסופי ל-almogedit.com (Cloudflare, גרירה. עובד גם ב-Workers וגם ב-Pages): python3 _src/release.py יעד.zip
# ההבדל מהסקיצה ב-GitHub: כתובות, שורת האחסון, בלי noindex ובלי שורת הסקיצה, עמוד 404, ורק קבצים שבשימוש
import re,sys,zipfile,pathlib
R=pathlib.Path(__file__).resolve().parent.parent;U='https://almogedit.com/'
def sub(s,a,b,n=1):
    assert s.count(a)==n,(a[:60],s.count(a));return s.replace(a,b)
P={}
for n in ('index.html','accessibility.html','privacy.html'):
    s=(R/n).read_text(encoding='utf-8')
    s=sub(s,'<meta name="robots" content="noindex">\n','')
    s,k=re.subn(r'<p( class="draft")?>סקיצה שהכין Next Point\. זה לא האתר הרשמי של העסק\.</p>','',s);assert k==1
    # הגופן של דן נטען רק אם הקובץ שלו נמצא באתר. אין קובץ: נשארים ב-Rubik
    s,k=re.subn(r'''<script>(/\*[^*]*\*/\s*)?if\(/\(\^\|\\\.\)almogedit.*?</script>''',lambda m:'''<script>if(window.FontFace)new FontFace('PloniDisplay','url(/fonts/ploni-ultrabold.otf)',{weight:'800 900'}).load().then(function(f){document.fonts.add(f);document.documentElement.style.setProperty('--ls','-.012em')}).catch(function(){})</script>''',s,flags=re.S);assert k==1,n
    if n=='index.html':
        s=s.replace('https://ofirkingmessi-star.github.io/danalmog-site/',U)
        s=sub(s,'<link rel="icon"','<link rel="canonical" href="'+U+'">\n<link rel="icon"')
        s=sub(s,'<script>\n(function(){\n var R=document.documentElement,o=','<script>\n'+(R/'_src/ios.js').read_text(encoding='utf-8')+'</script>\n<script>\n(function(){\n var R=document.documentElement,o=')
        s=sub(s,'</style>\n<script>','.sl.mute::after{content:"נגיעה מפעילה קול";position:absolute;top:76px;left:50%;transform:translateX(-50%);padding:6px 16px;border-radius:20px;background:rgba(0,0,0,.65);font-weight:700;white-space:nowrap;pointer-events:none}\n</style>\n<script>')
        s=s.replace('.draft{flex-basis:100%;font-size:15px}\n','')
    if n=='privacy.html':
        s,k=re.subn(r'<li><strong>GitHub Pages\.</strong>.*?</li>','<li><strong>Cloudflare.</strong> האתר מאוחסן ומוגש דרך Cloudflare. כמו כל שירות אחסון, היא מעבדת נתונים טכניים של הגלישה, כגון כתובת IP, סוג הדפדפן ומועד הבקשה, לצורך הגשת הדפים, אבטחה ומניעת שימוש לרעה. אינני משתמש בנתונים אלה כדי לזהות מבקרים.</li>',s);assert k==1
    if n=='privacy.html': # באתר של דן פועלת ספירת הכניסות של Cloudflare (נבדק 23.12.2026)
        s=sub(s,'האתר אינו משתמש בעוגיות מעקב, בכלי אנליטיקה או בפרסום.','האתר אינו משתמש בעוגיות מעקב או בפרסום. לספירת כניסות ולמדידת מהירות הטעינה פועל בו Cloudflare Web Analytics, שעובד בלי עוגיות ומציג לי נתונים כלליים בלבד.')
    assert not re.search('github|noindex|סקיצה',s,re.I),n
    P[n]=s
a=P['accessibility.html'];h=a[:a.index('<main')]
h=h.replace('הצהרת נגישות | דן אלמוג','העמוד לא נמצא | דן אלמוג').replace('href="img/','href="/img/').replace('url(fonts/','url(/fonts/')
P['404.html']=h+'<main id="main" tabindex="-1">\n<h1>העמוד לא נמצא</h1>\n<p style="margin-top:16px"><a href="/">לדף של דן</a></p>\n</main>\n</body>\n</html>\n'
used=set(re.findall(r'(?:img|v|fonts)/[\w.-]+\.(?:jpg|webp|png|mp4|woff2)',''.join(P.values())))|{'og.jpg'}
out=pathlib.Path(sys.argv[1])
with zipfile.ZipFile(out,'w',zipfile.ZIP_DEFLATED) as z:
    for n,s in P.items():z.writestr(n,s)
    for f in sorted(used):z.write(R/f,f,zipfile.ZIP_STORED if not f.endswith('html') else None)
print(out,out.stat().st_size,len(P)+len(used))
