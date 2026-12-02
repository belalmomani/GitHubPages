(function(){var q=document.getElementById('q'),r=document.getElementById('sr'),D=null,L=false;
function n(s){return s.replace(/[\u064B-\u0652\u0640]/g,'').replace(/[إأآ]/g,'ا').replace(/ى/g,'ي').replace(/ة/g,'ه').toLowerCase()}
var P=null;function load(c){if(D)return c();P=c;if(L)return;L=true;fetch('search.json').then(function(x){return x.json()}).then(function(j){D=j.map(function(e){e.n=n(e.h+' '+e.t);return e});P()}).catch(function(){r.style.display='block';r.textContent='تعذّر تحميل الفهرس (افتح الدليل من الموقع)'})}
function go(){var v=n(q.value.trim());if(v.length<2){r.style.display='none';return}
var w=v.split(/\s+/),o=[];D.forEach(function(e){var s=0;for(var i=0;i<w.length;i++){var k=e.n.indexOf(w[i]);if(k<0){s=-1;break}s+=1+(n(e.h).indexOf(w[i])>=0?5:0)}if(s>0)o.push([s,e])});
o.sort(function(a,b){return b[0]-a[0]});r.innerHTML='';
if(!o.length){r.style.display='block';r.textContent='لا نتائج. جرّب كلمة أخرى';return}
o.slice(0,8).forEach(function(x){var e=x[1],a=document.createElement('a');a.href=e.u;var b=document.createElement('b');b.textContent=e.h||e.p;a.appendChild(b);var sm=document.createElement('small'),k=e.n.indexOf(w[0]),tx=e.t;sm.textContent=e.p+' — '+tx.substr(Math.max(0,k-20),90);a.appendChild(sm);r.appendChild(a)});r.style.display='block'}
q.addEventListener('input',function(){load(go)});q.addEventListener('focus',function(){load(function(){})});
document.addEventListener('click',function(e){if(!r.contains(e.target)&&e.target!==q)r.style.display='none'})})();