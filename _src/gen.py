import re,os
s=open('site/index.html').read()
# --- מה שמשותף לשלוש הגרסאות
a=s.index('/* הפתיחה: הסרטון של אור נערך');b=s.index('.copy{position:absolute;z-index:3')
s=s[:a]+'/*OPT*/'+s[b:]
a=s.index(' <div class="cut">');b=s.index(' <div class="copy">');s=s[:a]+'<!--OPT-->'+s[b:]
s=re.sub(r' \.cut\{top:50%[^\n]*\n','/*OPTD*/\n',s)
s=s.replace('/*OPTD*/\n}','}\n/*OPTD*/').replace('/*OPTD*/','',1) if False else s
s=s.replace('img/steps-poster.jpg">\n<style>','img/pain-poster.jpg">\n<style>')
base='''.fade{position:absolute;inset:0;z-index:2;pointer-events:none;background:linear-gradient(180deg,rgba(8,10,16,.7) 0,rgba(8,10,16,0) 14%,rgba(8,10,16,0) 36%,rgba(8,10,16,.93) 57%,#080a10 66%)}
/* שתי שכבות טקסט באותו מקום: .pain (הכאב) ואז .main. הכפתור לא זז ותמיד גלוי */
.txt{display:grid;align-items:end}.txt>*{grid-area:1/1}
.pain{visibility:hidden;margin-bottom:var(--s3);font:700 calc(var(--h1)*.9)/.95 Karantina,Heebo,sans-serif;color:var(--ink)}
.pain i,.l{display:inline-block;overflow:hidden;vertical-align:top;font-style:normal;padding-bottom:.04em}
.pain i span,.l>span{display:inline-block}
.p0 .pain,.p1 .pain{visibility:visible}
.p0 .pain i span{animation:up .34s cubic-bezier(.16,.9,.25,1) both;animation-delay:calc(var(--i)*55ms)}
.p1 .pain i span{animation:out .16s ease-in both}
.p0 .main{visibility:hidden}
.p1 .main .l>span{animation:up .42s cubic-bezier(.16,.9,.25,1) both;animation-delay:calc(.1s + var(--i)*70ms)}
.p1 .main p{animation:in .4s .3s both}
@keyframes up{from{transform:translateY(105%)}to{transform:none}}
@keyframes out{to{transform:translateY(-110%)}}
@keyframes in{from{opacity:0}to{opacity:1}}
'''
wrap=lambda t:' '.join(f'<i style="--i:{i}"><span>{w}</span></i>' for i,w in enumerate(t.split()))
H1='<h1><span class="l" style="--i:0"><span>סרטונים</span></span><br><span class="l" style="--i:1"><span>שמביאים <b>פניות</b></span></span><small><span class="l" style="--i:2"><span>לעסק שלך</span></span></small></h1>'
core='''<script>
(function(){
 var R=document.documentElement,o=document.getElementById('ov'),bg=document.getElementById('wv'),wa=document.getElementById('wa'),done=false,RM=matchMedia('(prefers-reduced-motion: reduce)').matches;
 var CUT=__CUT__; // בשנייה הזאת הכאב מתחלף בפתרון
 function play(v){if(!v)return;var p=v.play();if(p)p.catch(function(){})}
 function end(){if(done)return;done=true;R.classList.remove('p0');R.classList.add('p1');AFTER()}
 __JS__
 if(R.classList.contains('p0')){
  BEFORE();
  var safe=setTimeout(end,2400);
  (function tick(){if(done)return;if(o.currentTime>=CUT){clearTimeout(safe);return end()}requestAnimationFrame(tick)})();
  // נגיעה או גלילה מדלגת
  ['pointerdown','wheel','keydown','touchmove'].forEach(function(e){addEventListener(e,function(){if(!done&&o.currentTime<1.42&&o.readyState)o.currentTime=1.42;end()},{once:true,passive:true})});
 }
 // אחרי הסיבוב הראשון חוזרים רק על החלק הערוך, לא על הגולמי
 o.addEventListener('ended',function(){o.currentTime=1.75;play(o)});
 if('IntersectionObserver' in window){
  if(!RM)(function(){var io=new IntersectionObserver(function(es){es.forEach(function(e){var on=e.intersectionRatio>.05;(e.target.id==='scene'?[bg]:[o,wa]).forEach(function(v){if(v)on?play(v):v.pause()})})},{threshold:[0,.05,.3]});io.observe(document.querySelector('.hero'));io.observe(document.getElementById('scene'))})();
'''
live='<video id="ov" src="v/pain.mp4" poster="img/pain-poster.jpg" muted playsinline preload="auto" aria-label="סרטון של אור קדוש: קודם הצילום הגולמי, ואז אחרי העריכה של דן"></video>'
O={}
# 1. השאלה: הגולמי על כל המסך, ואז המצלמה מתרחקת לקיר
O['1']=dict(pain='כמה פניות הביא הסרטון האחרון שלך?',h1=H1,p='15 פניות הגיעו מהסרטון שבאמצע',cut=1.4,
css='''.wall{position:absolute;left:50%;top:28%;width:var(--w);--w:114vw;aspect-ratio:846/1476;transform:translate(-50%,-50%);will-change:transform}
.wall>video{position:absolute;inset:0;width:100%;height:100%;opacity:.78}
.live{position:absolute;left:34.04%;top:33.74%;width:31.91%;height:32.52%;border-radius:calc(var(--w)*.031);overflow:hidden;background:#222 url(img/pain-poster.jpg) center/cover;box-shadow:0 10px 40px rgba(0,0,0,.6);transition:border-radius .5s}
.live video{width:100%;height:100%;object-fit:cover;display:block}
.p0 .live{border-radius:0}
.wall.go{transition:transform .62s cubic-bezier(.6,0,.1,1)}
''',cssd=''' .wall{--w:min(50vw,760px);left:27%;top:50%}
 .fade{background:linear-gradient(270deg,#080a10 44%,rgba(8,10,16,0) 62%)}
''',html=f''' <div class="wall" id="wall"><video id="wa" src="v/wall.mp4" poster="img/wall.jpg" muted loop playsinline preload="auto" aria-hidden="true" tabindex="-1"></video><div class="live">{live}</div></div>
 <div class="fade"></div>
''',js='''var w=document.getElementById('wall');
 function BEFORE(){
  var c=w.querySelector('.live').getBoundingClientRect(),b=w.getBoundingClientRect(),W=innerWidth,H=innerHeight,m=W<900;
  var h=m?H*.66:H,s=m?Math.max(W/c.width,h/c.height)*1.01:h/c.height; // בטלפון ממלאים את החלק העליון, והטקסט מתחתיו
  var dx=(m?W/2:b.left+b.width/2)-(b.left+b.width/2),dy=(m?h/2+10:H/2)-(b.top+b.height/2);
  w.style.transform='translate(calc(-50% + '+dx+'px),calc(-50% + '+dy+'px)) scale('+s+')';
 }
 function AFTER(){w.classList.add('go');w.style.transform=''}''')
# 2. הגלילה: סרטונים גולמיים נגללים מהר, והפיד נעצר על הערוך
cells=[(0,0),(2,0),(2,2)]
feed=''.join(f'<div class="c raw" style="background-position:{i*20}% 0"></div>' for i in(0,3,1,4,2,5,3,0,4,1))
O['2']=dict(pain='השקעת בסרטון, ואנשים גללו הלאה',h1=H1,p='רעיון ועריכה לבעלי עסקים',cut=1.4,
css='''.feed{position:absolute;left:0;right:0;top:0;height:100%;overflow:hidden;--ch:min(100vw,calc(100vh - 430px))}
@supports(height:100svh){.feed{--ch:min(100vw,calc(100svh - 430px))}}
.col{position:absolute;left:50%;top:var(--s5);width:calc(var(--ch)*.5625);margin-left:calc(var(--ch)*-.28125);will-change:transform}
.c{position:relative;height:var(--ch);margin-bottom:14px;border-radius:12px;overflow:hidden;background:#15171f}
.raw{background:url(img/feed.jpg) 0 0/600% 100%}
.c.work{width:100%}
.work{background:url(img/wall.jpg);background-size:313.4% 307.6%;opacity:.7}
.c video{width:100%;height:100%;object-fit:cover;display:block}
.past{position:absolute;bottom:100%;left:0;right:0}
.top{position:absolute;bottom:calc(100% + 14px);left:0;right:0;margin:0}
.p0 .top,.p0 .side{opacity:0}
.side{position:absolute;top:calc(var(--ch)*.12);width:100%;height:var(--ch);margin:0;transition:opacity .5s .1s}
.side.r{left:calc(100% + 14px)}.side.q{right:calc(100% + 14px)}.top{transition:opacity .5s .1s}
''',cssd=''' .feed{right:auto;width:54vw;--ch:min(64vh,560px)}.col{top:18vh}
 .fade{background:linear-gradient(270deg,#080a10 44%,rgba(8,10,16,0) 60%)}
''',html=f''' <div class="feed"><div class="col" id="col">
  <div class="c">{live}</div>
  <canvas class="c work top" width="270" height="480" data-c="0" data-r="0" style="background-position:0% 0%"></canvas><canvas class="c work side r" width="270" height="480" data-c="1" data-r="2" style="background-position:50% 100%"></canvas><canvas class="c work side q" width="270" height="480" data-c="0" data-r="1" style="background-position:0% 50%"></canvas>
  <video id="wa" src="v/wall.mp4" muted loop playsinline preload="auto" aria-hidden="true" tabindex="-1" style="position:absolute;width:2px;height:2px;opacity:.01"></video>
  <div class="past" id="past" hidden aria-hidden="true">{feed}</div>
 </div></div>
 <div class="fade"></div>
''',js='''var col=document.getElementById('col'),past=document.getElementById('past');
 function BEFORE(){ // הפיד רץ 1.35 שניות, מהר ואז בלימה
  past.hidden=false;var h=past.offsetHeight-innerHeight*.2;
  if(col.animate)col.animate([{transform:'translateY('+h+'px)'},{transform:'translateY('+h*.1+'px)',offset:.72,easing:'cubic-bezier(.1,.8,.2,1)'},{transform:'none'}],{duration:1450,easing:'linear',fill:'backwards'});
 }
 function AFTER(){setTimeout(function(){past.hidden=true},300);
  var C=[].slice.call(document.querySelectorAll('canvas.work')); // הסרטונים בצדדים רצים, מתוך סרטון הקיר
  setInterval(function(){if(!wa.paused&&wa.readyState>1)C.forEach(function(c){c.getContext('2d').drawImage(wa,c.dataset.c*288+3,c.dataset.r*498+3,264,474,0,0,270,480)})},50)}''')
# 3. המילה: הכותרת במקום מההתחלה, ורק מילה אחת מתחלפת
O['3']=dict(pain=None,h1='<h1>סרטונים<br>שמביאים <span class="sw"><s aria-hidden="true">צפיות</s><b>פניות</b></span><small>לעסק שלך</small></h1>',p='רעיון ועריכה לבעלי עסקים',painp='קיבלת צפיות, ואף אחד לא שלח הודעה',cut=1.4,
css='''.full{position:absolute;inset:0 0 auto 0;height:72%;overflow:hidden}
.full video{width:100%;height:100%;object-fit:cover;object-position:50% 22%;display:block;transition:filter .3s}
.p0 .full video{filter:grayscale(.75) brightness(.72)}
.sw{display:inline-grid;overflow:hidden;vertical-align:bottom;line-height:1;margin-block:-.07em}
.sw>*{grid-area:1/1;font-weight:700}
.sw s{text-decoration:none;visibility:hidden;color:var(--mute);background:linear-gradient(var(--ink),var(--ink)) 100% 56%/0 .07em no-repeat}
.p0 .sw s{visibility:visible;animation:strike .22s 1.05s ease-out forwards}
.p0 .sw b{visibility:hidden}
.p1 .sw s{visibility:visible;background-size:100% .07em;animation:out .2s ease-in both}
.p1 .sw b{animation:up .4s .1s cubic-bezier(.16,.9,.25,1) both}
@keyframes strike{to{background-size:100% .07em}}
.pp{display:grid}.pp>*{grid-area:1/1}.pp .was{visibility:hidden;color:var(--ink);font-weight:700}
.p0 .pp .was{visibility:visible}.p0 .pp .now{visibility:hidden}.p1 .pp .now{animation:in .4s .15s both}
.p1 .main p{animation:none}.p1 .main p.now{animation:in .4s .15s both}
''',cssd=''' .full{inset:0 auto 0 0;width:52vw;height:100%}.full video{object-position:50% 30%}
 .fade{background:linear-gradient(270deg,#080a10 48%,rgba(8,10,16,0) 78%),linear-gradient(0deg,#080a10,rgba(8,10,16,0) 25%)}
''',html=f' <div class="full">{live}</div>\n <div class="fade"></div>\n',js='function BEFORE(){}\n function AFTER(){}')
for k,v in O.items():
    t=s.replace('/*OPT*/',base+(('.p0 .main{visibility:visible}\n') if k=='3' else '')+v['css']).replace('<!--OPT-->',v['html']).replace('/*OPTD*/\n',v['cssd'])
    a=t.index('  <h1>');b=t.index('  <a class="btn"')
    p=f'<p>{v["p"]}</p>' if k!='3' else f'<div class="pp"><p class="was" aria-hidden="true">{v["painp"]}</p><p class="now">{v["p"]}</p></div>'
    pain=f'<div class="pain" aria-hidden="true">{wrap(v["pain"])}</div>' if v['pain'] else ''
    t=t[:a]+f'  <div class="txt">{pain}<div class="main">{v["h1"]}{p}</div></div>\n'+t[b:]
    t=t.replace('</head>',"<script>if(!matchMedia('(prefers-reduced-motion: reduce)').matches)document.documentElement.classList.add('p0')</script>\n</head>")
    a=t.index("<script>\n(function(){\n var o=");b=t.index("  var p=document.getElementById('pv')")
    t=t[:a]+core.replace('__CUT__',str(v['cut'])).replace('__JS__',v['js'])+t[b:]
    t=t.replace('<meta charset="utf-8">','<meta charset="utf-8">\n<base href="../">',1)
    if k=='3':t=t.replace('.p0 .main{visibility:hidden}\n','')
    os.makedirs('site/'+k,exist_ok=True);open(f'site/{k}/index.html','w').write(t)
