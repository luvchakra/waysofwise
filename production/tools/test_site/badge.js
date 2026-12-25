
/* Added only to the test copy (production/tools/test_site.py): a TEST label on every page, so nobody mistakes it for the live site. */
(function(){
  if (typeof document === 'undefined') return;
  function mark(){
    if (document.getElementById('test-site')) return;
    var d = document.createElement('div'); d.id = 'test-site'; d.textContent = 'TEST';
    d.style.cssText = 'position:fixed;left:0;bottom:45%;z-index:2147483647;background:#d6005c;color:#fff;font:800 11px/1 sans-serif;letter-spacing:1px;padding:8px 4px;border-radius:0 6px 6px 0;writing-mode:vertical-rl;pointer-events:none';
    document.body.appendChild(d); document.title = 'TEST: ' + document.title;
  }
  if (document.body) mark(); else document.addEventListener('DOMContentLoaded', mark);
})();
