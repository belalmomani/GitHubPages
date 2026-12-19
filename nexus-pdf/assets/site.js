(function(){
  var c=window.NEXUS||{};
  var soon=document.documentElement.lang==='ar'?'قريباً':'Coming soon';
  function fill(sel,fn){[].forEach.call(document.querySelectorAll(sel),fn)}
  fill('[data-cfg="email"]',function(e){e.textContent=c.email||'';if(e.tagName==='A')e.href='mailto:'+(c.email||'')});
  fill('[data-cfg="developer"]',function(e){e.textContent=c.developer||''});
  fill('[data-cfg="updated"]',function(e){e.textContent=c.updated||''});
  fill('[data-dl]',function(a){
    var u=c[a.getAttribute('data-dl')];
    if(u){a.href=u;a.removeAttribute('aria-disabled');}
    else{a.removeAttribute('href');a.setAttribute('aria-disabled','true');a.textContent=soon;}
  });
  var b=document.getElementById('menuBtn'),n=document.getElementById('mainNav');
  if(b&&n){b.addEventListener('click',function(){var o=n.classList.toggle('open');b.setAttribute('aria-expanded',o)})}
  if('IntersectionObserver' in window){
    var io=new IntersectionObserver(function(es){es.forEach(function(e){if(e.isIntersecting){e.target.classList.add('in');io.unobserve(e.target)}})},{threshold:.12});
    fill('.reveal',function(e){io.observe(e)});
  }else{fill('.reveal',function(e){e.classList.add('in')})}
})();
