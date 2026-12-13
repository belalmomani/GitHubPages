(function(){
  var c = window.SITE_CONFIG || {};
  if (c.exeUrl) document.querySelectorAll('[data-exe]').forEach(function(a){ a.href = c.exeUrl; });
  if (c.playUrl) document.querySelectorAll('[data-play]').forEach(function(el){
    if (el.tagName === 'A') { el.href = c.playUrl; return; }
    var a = document.createElement('a');
    a.className = el.className.replace('disabled','ghost'); a.href = c.playUrl; a.rel = 'noopener';
    a.textContent = '\u25B6 Google Play'; el.replaceWith(a);
  });
})();
