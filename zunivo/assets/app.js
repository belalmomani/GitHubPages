(function(){var h=document.documentElement;
function setLang(l){h.lang=l;h.dir=l==='ar'?'rtl':'ltr';try{localStorage.setItem('zl',l)}catch(e){}var b=document.getElementById('lang');if(b)b.textContent=l==='ar'?'English':'العربية'}
var s;try{s=localStorage.getItem('zl')}catch(e){}
setLang(s||((navigator.language||'').slice(0,2)==='ar'?'ar':'en'));
document.addEventListener('DOMContentLoaded',function(){
document.getElementById('lang').onclick=function(){setLang(h.lang==='ar'?'en':'ar')};
var n=document.getElementById('nav');document.getElementById('burger').onclick=function(){n.classList.toggle('open')};
document.querySelectorAll('[data-y]').forEach(function(e){e.textContent=new Date().getFullYear()})})})();
