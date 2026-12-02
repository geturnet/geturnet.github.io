(function(){
var $=function(s,r){return (r||document).querySelector(s)},$$=function(s,r){return Array.prototype.slice.call((r||document).querySelectorAll(s))};
var hari=['Minggu','Senin','Selasa','Rabu','Kamis','Jumat','Sabtu'],bulan=['Januari','Februari','Maret','April','Mei','Juni','Juli','Agustus','September','Oktober','November','Desember'];
var d=new Date(),el=$('#tanggal');
if(el)el.textContent=hari[d.getDay()]+', '+d.getDate()+' '+bulan[d.getMonth()]+' '+d.getFullYear()+' | Geturnet Indonesia Newsroom';
function store(k,v){try{if(v===undefined)return localStorage.getItem(k);localStorage.setItem(k,v)}catch(e){return null}}
/* tema */
var tb=$('#themeBtn');
function setTheme(t){document.documentElement.setAttribute('data-theme',t);store('gn_theme',t);if(tb)tb.innerHTML=t==='dark'?'<i class="fas fa-sun"></i>':'<i class="fas fa-moon"></i>'}
setTheme(document.documentElement.getAttribute('data-theme')||'light');
if(tb)tb.addEventListener('click',function(){setTheme(document.documentElement.getAttribute('data-theme')==='dark'?'light':'dark')});
/* bahasa (Google Translate) */
function getLang(){var m=document.cookie.match(/googtrans=\/[^\/]+\/([^;]+)/);return m?m[1]:'id'}
var ls=$('#langSel'),cur=getLang();
if(ls){ls.value=cur;ls.addEventListener('change',function(){var v=this.value,h=location.hostname;
 if(v==='id'){['','; domain='+h,'; domain=.'+h].forEach(function(x){document.cookie='googtrans=; expires=Thu, 01 Jan 1970 00:00:00 GMT; path=/'+x})}
 else{document.cookie='googtrans=/id/'+v+'; path=/';document.cookie='googtrans=/id/'+v+'; path=/; domain='+h}
 location.reload()})}
if(cur!=='id'){window.gnTranslateInit=function(){new google.translate.TranslateElement({pageLanguage:'id',autoDisplay:false},'google_translate_element')};
 var s=document.createElement('script');s.src='https://translate.google.com/translate_a/element.js?cb=gnTranslateInit';document.head.appendChild(s)}
/* menu */
var nav=$('#navLinks'),ov=$('#overlay');
function closeMenu(){nav.classList.remove('active');ov.classList.remove('active')}
$('#menuToggle').addEventListener('click',function(){nav.classList.add('active');ov.classList.add('active')});
$('#sidebarClose').addEventListener('click',closeMenu);ov.addEventListener('click',closeMenu);
$$('.dropdown-toggle').forEach(function(t){t.addEventListener('click',function(e){e.preventDefault();var m=this.nextElementSibling;$$('.dropdown-menu.show').forEach(function(x){if(x!==m)x.classList.remove('show')});m.classList.toggle('show')})});
document.addEventListener('click',function(e){if(!e.target.closest('.dropdown-container'))$$('.dropdown-menu.show').forEach(function(x){x.classList.remove('show')})});
/* cari */
$('#searchForm').addEventListener('submit',function(e){e.preventDefault();var q=$('#q').value.trim();if(q)location.href='cari.html?q='+encodeURIComponent(q)});
var hasil=$('#hasil');
if(hasil&&window.GN_ARTICLES){
var q=(new URLSearchParams(location.search).get('q')||'').toLowerCase().trim(),inp=$('#q');if(inp)inp.value=q;
var list=window.GN_ARTICLES.filter(function(a){return q&&(a.t+' '+a.d+' '+a.c).toLowerCase().indexOf(q)>-1});
$('#judulCari').textContent=q?('Hasil pencarian: "'+q+'"'):'Cari berita';
if(!q)hasil.innerHTML='<div class="empty">Ketik kata kunci pada kolom pencarian di bagian atas halaman.</div>';
else if(!list.length)hasil.innerHTML='<div class="empty">Tidak ada artikel yang cocok. Coba kata kunci lain, misalnya "AI", "UMKM", atau "listrik".</div>';
else hasil.innerHTML=list.map(function(a){return '<div class="news-card"><a href="'+a.u+'"><img loading="lazy" src="'+a.i+'" alt=""></a><span class="category-tag">'+a.c+'</span><h3><a href="'+a.u+'">'+a.t+'</a></h3><p>'+a.d+'</p><div class="meta-info">'+a.dt+' &bull; '+a.rt+' mnt</div></div>'}).join('');
}
/* regional */
var rg=$('#regionalList');
if(rg){var w=new URLSearchParams(location.search).get('wilayah'),n=0;
$$('[data-wilayah]',rg).forEach(function(c){var ok=!w||c.getAttribute('data-wilayah')===w;c.style.display=ok?'':'none';if(ok)n++});
var jd=$('#judulRegional');if(w&&jd)jd.textContent='Regional: '+w;
var em=$('#regionalKosong');if(em&&w&&!n){em.style.display='block';$('#wilayahNama').textContent=w;$$('[data-wilayah]',rg).forEach(function(c){c.style.display=''})}}
/* cookie */
var ck=$('#cookie');if(!store('gn_cookie'))ck.classList.add('show');
$('#cookieOk').addEventListener('click',function(){ck.classList.remove('show');store('gn_cookie','1')});
/* ====== khusus artikel ====== */
var art=$('.article-body');
if(art){
/* progress bar */
var pb=$('#progress');window.addEventListener('scroll',function(){var h=document.documentElement,p=h.scrollTop/(h.scrollHeight-h.clientHeight);pb.style.width=Math.min(100,Math.max(0,p*100))+'%'},{passive:true});
/* view counter */
var vEl=$('#views');
if(vEl){var key=vEl.getAttribute('data-key'),seen='gn_seen_'+key,base='https://api.counterapi.dev/v1/geturnet-id/'+encodeURIComponent(key),inc=!sessionStorageGet(seen);
 function sessionStorageGet(k){try{return sessionStorage.getItem(k)}catch(e){return null}}
 function show(n){vEl.textContent=Number(n).toLocaleString('id-ID')}
 function local(){var k='gn_views_'+key,n=parseInt(store(k)||'0',10)+(inc?1:0);store(k,n);show(n)}
 fetch(base+(inc?'/up':'')).then(function(r){if(!r.ok)throw 0;return r.json()}).then(function(j){if(typeof j.count!=='number')throw 0;show(j.count);if(inc)try{sessionStorage.setItem(seen,'1')}catch(e){}}).catch(local)}
/* audio */
var pl=$('#player');
if(pl&&'speechSynthesis'in window){
 var ss=window.speechSynthesis,bt=$('#plPlay'),stb=$('#plStop'),sp=$('#plSpeed'),st=$('#plStatus'),items=[],idx=0,state='stop';
 var map={id:'id-ID',en:'en-US',ms:'ms-MY','zh-CN':'zh-CN',ja:'ja-JP',ko:'ko-KR',ar:'ar-SA',es:'es-ES',fr:'fr-FR',de:'de-DE',hi:'hi-IN'};
 function build(){items=[];var t=$('.article h1');if(t)items.push({el:t,tx:t.textContent});$$('p,h2,li,blockquote',art).forEach(function(e){var x=e.textContent.trim();if(x)items.push({el:e,tx:x})})}
 function voice(){var l=map[getLang()]||'id-ID',v=ss.getVoices();return v.filter(function(x){return x.lang.replace('_','-').toLowerCase()===l.toLowerCase()})[0]||v.filter(function(x){return x.lang.toLowerCase().indexOf(l.slice(0,2).toLowerCase())===0})[0]||null}
 function clear(){$$('.reading').forEach(function(e){e.classList.remove('reading')})}
 function speak(){if(idx>=items.length){stop();st.textContent='Selesai';return}
  var it=items[idx];clear();it.el.classList.add('reading');if(idx>0)it.el.scrollIntoView({block:'center',behavior:'smooth'});
  var u=new SpeechSynthesisUtterance(it.tx),v=voice();u.lang=map[getLang()]||'id-ID';if(v)u.voice=v;u.rate=parseFloat(sp.value);
  u.onend=function(){if(state==='play'){idx++;speak()}};u.onerror=function(){if(state==='play'){idx++;speak()}};
  st.textContent='Membaca '+(idx+1)+'/'+items.length;ss.speak(u)}
 function stop(){state='stop';ss.cancel();clear();idx=0;bt.innerHTML='<i class="fas fa-play"></i> Dengarkan';st.textContent='Dengarkan artikel ini'}
 bt.addEventListener('click',function(){
  if(state==='stop'){build();state='play';idx=0;bt.innerHTML='<i class="fas fa-pause"></i> Jeda';ss.cancel();speak()}
  else if(state==='play'){state='pause';ss.pause();bt.innerHTML='<i class="fas fa-play"></i> Lanjut'}
  else{state='play';ss.resume();bt.innerHTML='<i class="fas fa-pause"></i> Jeda'}});
 stb.addEventListener('click',stop);
 sp.addEventListener('change',function(){if(state==='play'){ss.cancel();speak()}});
 window.addEventListener('beforeunload',function(){ss.cancel()});
 if(ss.onvoiceschanged!==undefined)ss.onvoiceschanged=function(){};
}else if(pl){pl.style.display='none'}
var cp=$('#copyLink');if(cp)cp.addEventListener('click',function(){if(navigator.clipboard)navigator.clipboard.writeText(location.href).then(function(){cp.textContent='Tersalin'})});
}
})();
