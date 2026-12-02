(function(){
var $=function(s){return document.querySelector(s)},$$=function(s){return Array.prototype.slice.call(document.querySelectorAll(s))};
var num=function(id){return parseFloat(($(id).value||'').toString().replace(',','.'))};
var rp=function(n){return 'Rp '+Math.round(n).toLocaleString('id-ID')};
function show(name){$$('.tool').forEach(function(t){t.classList.toggle('on',t.id==='t-'+name)});$$('.tabs button').forEach(function(b){b.classList.toggle('on',b.dataset.tool===name)});if(history.replaceState)history.replaceState(null,'','#'+name)}
$$('.tabs button').forEach(function(b){b.addEventListener('click',function(){show(b.dataset.tool)})});
show((location.hash||'#kata').slice(1)&&$('#t-'+(location.hash||'#kata').slice(1))?(location.hash||'#kata').slice(1):'kata');
/* 1. kata */
$('#kataIn').addEventListener('input',function(){var t=this.value,w=(t.trim().match(/\S+/g)||[]).length,s=(t.match(/[^.!?]+[.!?]*/g)||[]).filter(function(x){return x.trim()}).length,p=t.split(/\n+/).filter(function(x){return x.trim()}).length;
$('#kataOut').innerHTML='<div><b>'+w+'</b>kata</div><div><b>'+t.length+'</b>karakter</div><div><b>'+t.replace(/\s/g,'').length+'</b>tanpa spasi</div><div><b>'+s+'</b>kalimat</div><div><b>'+p+'</b>paragraf</div><div><b>'+Math.max(w?1:0,Math.ceil(w/200))+'</b>menit baca</div>'});
/* 2. BMI */
$('#bmiGo').addEventListener('click',function(){var b=num('#bmiB'),t=num('#bmiT')/100;if(!(b>0&&t>0)){$('#bmiOut').textContent='Isi berat (kg) dan tinggi (cm) dengan angka yang valid.';return}
var v=b/(t*t),k=v<18.5?'Berat badan kurang':v<25?'Normal':v<27?'Berat badan lebih':'Obesitas';
$('#bmiOut').textContent='BMI: '+v.toFixed(1)+' ('+k+')\nKategori mengacu pada batas Asia-Pasifik/Kemenkes. BMI hanyalah alat skrining, bukan diagnosis. Konsultasikan dengan tenaga kesehatan.'});
/* 3. cicilan */
$('#cilGo').addEventListener('click',function(){var p=num('#cilP'),r=num('#cilR')/100/12,n=num('#cilN');if(!(p>0&&n>0&&r>=0)){$('#cilOut').textContent='Isi pokok pinjaman, bunga per tahun, dan tenor dengan angka valid.';return}
var m=r===0?p/n:p*r/(1-Math.pow(1+r,-n));
$('#cilOut').textContent='Cicilan per bulan: '+rp(m)+'\nTotal pembayaran: '+rp(m*n)+'\nTotal bunga: '+rp(m*n-p)+'\n(Perhitungan anuitas; biaya provisi/asuransi tidak dihitung.)'});
/* 4. PPN & diskon */
$('#ppnGo').addEventListener('click',function(){var h=num('#ppnH'),d=num('#ppnD')||0,t=num('#ppnT')||0;if(!(h>0)){$('#ppnOut').textContent='Isi harga dengan angka valid.';return}
var a=h*(1-d/100),pj=a*t/100;$('#ppnOut').textContent='Harga setelah diskon: '+rp(a)+'\nPajak ('+t+'%): '+rp(pj)+'\nTotal bayar: '+rp(a+pj)});
/* 5. konverter */
var U={suhu:['Celsius','Fahrenheit','Kelvin'],panjang:['meter','kilometer','centimeter','mil','kaki','inci'],berat:['kilogram','gram','pon','ons']};
var f={meter:1,kilometer:1000,centimeter:.01,mil:1609.344,kaki:.3048,inci:.0254,kilogram:1,gram:.001,pon:.45359237,ons:.028349523};
function fillU(){var k=$('#kvJ').value,o=U[k].map(function(x){return '<option>'+x+'</option>'}).join('');$('#kvA').innerHTML=o;$('#kvB').innerHTML=o;$('#kvB').selectedIndex=1}
$('#kvJ').addEventListener('change',fillU);fillU();
$('#kvGo').addEventListener('click',function(){var v=num('#kvV'),j=$('#kvJ').value,a=$('#kvA').value,b=$('#kvB').value,r;if(isNaN(v)){$('#kvOut').textContent='Isi nilai dengan angka.';return}
if(j==='suhu'){var c=a==='Celsius'?v:a==='Fahrenheit'?(v-32)*5/9:v-273.15;r=b==='Celsius'?c:b==='Fahrenheit'?c*9/5+32:c+273.15}else r=v*f[a]/f[b];
$('#kvOut').textContent=v+' '+a+' = '+(Math.round(r*10000)/10000)+' '+b});
/* 6. slug */
$('#slugIn').addEventListener('input',function(){$('#slugOut').textContent=this.value.toLowerCase().normalize('NFD').replace(/[\u0300-\u036f]/g,'').replace(/[^a-z0-9\s-]/g,'').trim().replace(/[\s-]+/g,'-')||'(slug akan tampil di sini)'});
/* 7. meta tag */
function meta(){var t=$('#mT').value,d=$('#mD').value,u=$('#mU').value||'https://geturnet.github.io/',i=$('#mI').value;
var esc=function(s){return s.replace(/&/g,'&amp;').replace(/"/g,'&quot;').replace(/</g,'&lt;')};
$('#mTc').textContent=t.length+'/60';$('#mDc').textContent=d.length+'/160';
$('#mSerp').innerHTML='<div class="t">'+esc(t.slice(0,60)||'Judul halaman')+'</div><div class="u">'+esc(u)+'</div><div class="d">'+esc(d.slice(0,160)||'Deskripsi halaman akan tampil di sini.')+'</div>';
$('#mOut').textContent='<title>'+esc(t)+'</title>\n<meta name="description" content="'+esc(d)+'">\n<link rel="canonical" href="'+esc(u)+'">\n<meta property="og:type" content="website">\n<meta property="og:title" content="'+esc(t)+'">\n<meta property="og:description" content="'+esc(d)+'">\n<meta property="og:url" content="'+esc(u)+'">'+(i?'\n<meta property="og:image" content="'+esc(i)+'">':'')+'\n<meta name="twitter:card" content="summary_large_image">'}
['#mT','#mD','#mU','#mI'].forEach(function(s){$(s).addEventListener('input',meta)});meta();
$('#mCopy').addEventListener('click',function(){var t=$('#mOut').textContent;if(navigator.clipboard)navigator.clipboard.writeText(t).then(function(){$('#mCopy').textContent='Tersalin'})});
})();
