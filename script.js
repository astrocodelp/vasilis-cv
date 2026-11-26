(function () {
  var live = document.getElementById('live');
  var skillCode = document.getElementById('skill-code');

  function fallbackCopy(text) {
    var ta = document.createElement('textarea');
    ta.value = text;
    ta.setAttribute('readonly', '');
    ta.style.cssText = 'position:fixed;top:0;left:0;opacity:0';
    document.body.appendChild(ta);
    ta.select();
    try { document.execCommand('copy'); } catch (e) {}
    document.body.removeChild(ta);
  }

  function copy(text) {
    if (navigator.clipboard && navigator.clipboard.writeText) {
      return navigator.clipboard.writeText(text).catch(function () { fallbackCopy(text); });
    }
    fallbackCopy(text);
    return Promise.resolve();
  }

  document.querySelectorAll('.copy').forEach(function (btn) {
    var timer;
    btn.addEventListener('click', function () {
      var src = btn.getAttribute('data-copy');
      var text = src === 'skill' ? skillCode.textContent : document.querySelector(src).textContent;
      copy(text).then(function () {
        btn.classList.add('copied');
        if (live) live.textContent = 'Copied';
        clearTimeout(timer);
        timer = setTimeout(function () {
          btn.classList.remove('copied');
          if (live) live.textContent = '';
        }, 1600);
      });
    });
  });

  var trigger = document.getElementById('add-trigger');
  var pop = document.getElementById('add-pop');
  if (!trigger || !pop) return;

  function setOpen(open, returnFocus) {
    pop.setAttribute('data-state', open ? 'open' : 'closed');
    trigger.setAttribute('aria-expanded', open ? 'true' : 'false');
    if (open) {
      var first = pop.querySelector('button, a');
      if (first) first.focus({ preventScroll: true });
    } else if (returnFocus) {
      trigger.focus();
    }
  }
  function isOpen() { return pop.getAttribute('data-state') === 'open'; }

  trigger.addEventListener('click', function () { setOpen(!isOpen(), true); });
  document.addEventListener('keydown', function (e) {
    if (e.key === 'Escape' && isOpen()) setOpen(false, true);
  });
  document.addEventListener('pointerdown', function (e) {
    if (isOpen() && !pop.contains(e.target) && !trigger.contains(e.target)) setOpen(false, false);
  });
  pop.addEventListener('focusout', function (e) {
    if (isOpen() && e.relatedTarget && !pop.contains(e.relatedTarget) && e.relatedTarget !== trigger) setOpen(false, false);
  });
})();
