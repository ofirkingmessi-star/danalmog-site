/* אייפון וספארי מנגנים סרטון רק משרת ששולח חלקי קובץ (206). האחסון לא עושה את זה, ולכן שם מורידים את הסרטון שלם ומנגנים אותו מהזיכרון. בשאר הדפדפנים הקוד לא פועל */
(function(){
 if(!/^Apple/.test(navigator.vendor)||!window.fetch)return;
 var P=HTMLMediaElement.prototype,play=P.play,pause=P.pause,got={},ready={};
 var bad=fetch('v/or.mp4',{headers:{Range:'bytes=0-1'},cache:'no-store'}).then(function(r){if(r.body&&r.body.cancel)r.body.cancel();return r.status!==206}).catch(function(){return true});
 bad.then(function(b){if(!b){P.play=play;P.pause=pause}});
 function get(u){return got[u]||(got[u]=fetch(u).then(function(r){if(!r.ok)throw 0;return r.blob()}).then(function(b){return ready[u]=URL.createObjectURL(new Blob([b],{type:'video/mp4'}))}).catch(function(e){delete got[u];throw e}))}
 function url(v){return v.dataset.u||(v.dataset.u=v.getAttribute('src'))}
 function put(v){var u=url(v);if(!v.dataset.ok){v.dataset.ok=1;v.src=ready[u]}}
 P.play=function(){var v=this,u=url(v);v._w=true;
  if(ready[u]){put(v);return play.call(v)} // כבר בזיכרון: מנגנים מיד, בתוך הלחיצה, ולכן עם קול
  return bad.then(function(b){if(!b)return v._w?play.call(v):undefined;return get(u).then(function(){if(!v._w)return;put(v);return play.call(v)})})};
 P.pause=function(){this._w=false;return pause.call(this)};
 // מכינים את סרטוני העבודות אחרי שהדף עלה, אחד אחרי השני
 addEventListener('load',function(){setTimeout(function(){bad.then(function(b){if(b)[].reduce.call(document.querySelectorAll('#rail video'),function(p,v){return p.then(function(){return get(url(v))}).catch(function(){})},Promise.resolve())})},2500)});
})();
/* הדפדפן חסם קול והסרטון מתנגן מושתק: נגיעה ראשונה מפעילה קול במקום לעצור */
(function(){
 var L=document.getElementById('rail');
 function mark(e){var v=e.target;if(v.tagName==='VIDEO')v.parentNode.classList.toggle('mute',v.muted&&!v.paused)}
 ['play','volumechange','pause'].forEach(function(n){L.addEventListener(n,mark,true)});
 L.addEventListener('click',function(e){var v=e.target;if(v.tagName==='VIDEO'&&v.muted&&!v.paused){e.stopPropagation();v.muted=false}},true);
})();
