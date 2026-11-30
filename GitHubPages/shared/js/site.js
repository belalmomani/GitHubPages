(function () {
  var root = document.documentElement, KEY = 'site-lang';
  function apply(l) {
    root.setAttribute('data-lang', l); root.lang = l; root.dir = (l === 'ar' ? 'rtl' : 'ltr');
    var b = document.getElementById('lang'); if (b) b.textContent = (l === 'ar' ? 'EN' : 'عربي');
  }
  var saved = null; try { saved = localStorage.getItem(KEY); } catch (e) {}
  var first = saved || (((navigator.language || '').toLowerCase().indexOf('ar') === 0) ? 'ar' : 'en');
  apply(first);
  document.addEventListener('DOMContentLoaded', function () {
    apply(root.getAttribute('data-lang'));
    var b = document.getElementById('lang');
    if (b) b.addEventListener('click', function () {
      var n = root.getAttribute('data-lang') === 'ar' ? 'en' : 'ar'; apply(n);
      try { localStorage.setItem(KEY, n); } catch (e) {}
    });
    var y = document.getElementById('year'); if (y) y.textContent = new Date().getFullYear();
  });
})();
