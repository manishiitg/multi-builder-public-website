// AgentWorks launch site: shared behavior for home, pricing, enterprise, templates.
(function () {
  document.documentElement.classList.remove('no-js');

  // Sticky header border once the page scrolls.
  var header = document.querySelector('.site-header');
  if (header) {
    var onScroll = function () { header.classList.toggle('is-scrolled', window.scrollY > 8); };
    onScroll();
    window.addEventListener('scroll', onScroll, { passive: true });
  }

  // Mobile menu.
  var toggle = document.querySelector('[data-menu-toggle]');
  var menu = document.querySelector('[data-mobile-menu]');
  if (toggle && menu) {
    toggle.addEventListener('click', function () {
      var open = menu.classList.toggle('is-open');
      toggle.setAttribute('aria-expanded', open ? 'true' : 'false');
      toggle.setAttribute('aria-label', open ? 'Close menu' : 'Open menu');
    });
  }

  // Product dropdown: click to toggle, Escape or outside click to close.
  document.querySelectorAll('[data-drop]').forEach(function (drop) {
    var btn = drop.querySelector('[data-drop-btn]');
    var set = function (open) { drop.classList.toggle('is-open', open); btn.setAttribute('aria-expanded', open ? 'true' : 'false'); };
    btn.addEventListener('click', function (e) { e.stopPropagation(); set(!drop.classList.contains('is-open')); });
    document.addEventListener('click', function (e) { if (!drop.contains(e.target)) set(false); });
    document.addEventListener('keydown', function (e) { if (e.key === 'Escape') set(false); });
  });

  // Template filters: tabs set a category, the optional search box narrows by text.
  document.querySelectorAll('[data-tpl-filter]').forEach(function (root) {
    var tabs = root.querySelectorAll('[data-filter]');
    var cards = root.querySelectorAll('[data-cat]');
    var search = root.querySelector('[data-tpl-search]');
    var empty = root.querySelector('[data-tpl-empty]');
    var sections = root.querySelectorAll('[data-tpl-section]');
    var current = 'all';

    var apply = function () {
      var q = search ? search.value.trim().toLowerCase() : '';
      var shown = 0;
      cards.forEach(function (card) {
        var inCat = current === 'all' || card.getAttribute('data-cat').split(' ').indexOf(current) !== -1;
        var inText = !q || card.textContent.toLowerCase().indexOf(q) !== -1;
        var visible = inCat && inText;
        card.hidden = !visible;
        if (visible) shown += 1;
      });
      sections.forEach(function (section) {
        section.hidden = !section.querySelector('[data-cat]:not([hidden])');
      });
      if (empty) empty.classList.toggle('is-visible', shown === 0);
    };

    tabs.forEach(function (tab) {
      tab.addEventListener('click', function () {
        current = tab.getAttribute('data-filter');
        tabs.forEach(function (t) { t.setAttribute('aria-pressed', t === tab ? 'true' : 'false'); });
        apply();
      });
    });
    if (search) search.addEventListener('input', apply);
  });

  // Hero video: respect reduced motion (the poster frame shows the end state).
  var heroVideo = document.querySelector('[data-hero-video]');
  if (heroVideo && window.matchMedia && window.matchMedia('(max-width: 720px)').matches) {
    heroVideo.setAttribute('poster', '/assets/hero/goal-loop-poster-mobile.jpg');
  }
  if (heroVideo && window.matchMedia && window.matchMedia('(prefers-reduced-motion: reduce)').matches) {
    heroVideo.removeAttribute('autoplay');
    heroVideo.pause();
  }

  // Hero jobs: play the two example cards once; the counter follows the bars.
  var jobs = document.querySelector('[data-jobs]');
  var reduce = window.matchMedia && window.matchMedia('(prefers-reduced-motion: reduce)').matches;
  if (jobs && !reduce) {
    jobs.classList.add('anim');
    var num = jobs.querySelector('[data-count-to]');
    var steps = [1, 2, 3, 3, 4, 6];
    if (num) num.textContent = '0';
    requestAnimationFrame(function () {
      jobs.classList.add('play');
      steps.forEach(function (n, i) {
        setTimeout(function () { if (num) num.textContent = String(n); }, 500 + i * 400);
      });
    });
  }

  // Copy buttons: data-copy="<id of the element whose text to copy>".
  document.querySelectorAll('[data-copy]').forEach(function (btn) {
    btn.addEventListener('click', function () {
      var src = document.getElementById(btn.getAttribute('data-copy'));
      if (!src || !navigator.clipboard) return;
      navigator.clipboard.writeText(src.textContent.trim()).then(function () {
        var label = btn.textContent;
        btn.textContent = 'Copied';
        setTimeout(function () { btn.textContent = label; }, 1600);
      });
    });
  });

  // Precision Daylight interactive lens tabs & share-mode policy switcher (static HTML panels).
  document.querySelectorAll('[data-pd-tabs]').forEach(function (group) {
    var btns = group.querySelectorAll('[data-pd-lens]');
    var panes = group.querySelectorAll('[data-pd-panel]');
    btns.forEach(function (btn) {
      btn.addEventListener('click', function () {
        var key = btn.getAttribute('data-pd-lens');
        btns.forEach(function (b) {
          var on = b === btn;
          b.classList.toggle('is-active', on);
          b.setAttribute('aria-selected', on ? 'true' : 'false');
        });
        panes.forEach(function (p) {
          p.hidden = p.getAttribute('data-pd-panel') !== key;
        });
      });
    });
  });

  document.querySelectorAll('[data-pd-share-group]').forEach(function (group) {
    var btns = group.querySelectorAll('[data-pd-share]');
    var readouts = group.querySelectorAll('[data-pd-policy]');
    btns.forEach(function (btn) {
      btn.addEventListener('click', function () {
        var key = btn.getAttribute('data-pd-share');
        btns.forEach(function (b) {
          var on = b === btn;
          b.classList.toggle('is-active', on);
          b.setAttribute('aria-selected', on ? 'true' : 'false');
        });
        readouts.forEach(function (r) {
          r.hidden = r.getAttribute('data-pd-policy') !== key;
        });
      });
    });
  });

  // Reveal on scroll.
  var reveals = document.querySelectorAll('.reveal');
  if ('IntersectionObserver' in window && reveals.length) {
    var io = new IntersectionObserver(function (entries) {
      entries.forEach(function (entry) {
        if (entry.isIntersecting) {
          entry.target.classList.add('is-in');
          io.unobserve(entry.target);
        }
      });
    }, { rootMargin: '0px 0px -8% 0px', threshold: 0.08 });
    reveals.forEach(function (el) { io.observe(el); });
  } else {
    reveals.forEach(function (el) { el.classList.add('is-in'); });
  }
})();
