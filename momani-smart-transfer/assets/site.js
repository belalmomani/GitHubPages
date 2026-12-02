(function(){
  var d=document.documentElement,KEY='lang';
  function set(l){d.dataset.lang=l;d.lang=l;d.dir=l==='ar'?'rtl':'ltr';try{localStorage.setItem(KEY,l)}catch(e){}
    var b=document.getElementById('langbtn');if(b)b.textContent=l==='ar'?'English':'العربية';}
  var l;try{l=localStorage.getItem(KEY)}catch(e){}
  if(!l)l=(navigator.language||'ar').toLowerCase().indexOf('ar')===0?'ar':'en';
  set(l);
  document.addEventListener('click',function(e){
    if(e.target.id==='langbtn')set(d.dataset.lang==='ar'?'en':'ar');
    if(e.target.id==='menubtn')document.getElementById('nav').classList.toggle('open');
  });
})();
