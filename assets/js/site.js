(function () {
  'use strict';

  // 1. Interaction-Deferred Google Tag Manager (GTM-N6QSL634)
  var gtmLoaded = false;
  function loadGTM() {
    if (gtmLoaded) return;
    gtmLoaded = true;
    window.dataLayer = window.dataLayer || [];
    window.dataLayer.push({ 'gtm.start': new Date().getTime(), event: 'gtm.js' });
    var s = document.createElement('script');
    s.async = true;
    s.src = 'https://www.googletagmanager.com/gtm.js?id=GTM-N6QSL634';
    document.head.appendChild(s);
  }
  ['pointerdown', 'keydown', 'touchstart', 'scroll'].forEach(function (ev) {
    window.addEventListener(ev, loadGTM, { once: true, passive: true });
  });
  setTimeout(loadGTM, 4500);

  // 2. Accessible Mobile Navigation Drawer (Agentic Browsing 3/3 Compliant)
  var menuBtn = document.getElementById('menu-btn');
  var drawer = document.getElementById('mobile-drawer');
  var closeBtn = document.getElementById('close-drawer-btn');
  var backdrop = document.getElementById('drawer-backdrop');

  function openDrawer() {
    if (!drawer || !menuBtn) return;
    drawer.classList.remove('hidden');
    menuBtn.setAttribute('aria-expanded', 'true');
    document.body.style.overflow = 'hidden';
    if (closeBtn) closeBtn.focus();
  }

  function closeDrawer() {
    if (!drawer || !menuBtn) return;
    drawer.classList.add('hidden');
    menuBtn.setAttribute('aria-expanded', 'false');
    document.body.style.overflow = '';
    menuBtn.focus();
  }

  if (menuBtn && drawer) {
    menuBtn.addEventListener('click', openDrawer);
    if (closeBtn) closeBtn.addEventListener('click', closeDrawer);
    if (backdrop) backdrop.addEventListener('click', closeDrawer);
    drawer.querySelectorAll('a').forEach(function (a) {
      a.addEventListener('click', function () {
        drawer.classList.add('hidden');
        menuBtn.setAttribute('aria-expanded', 'false');
        document.body.style.overflow = '';
      });
    });
    document.addEventListener('keydown', function (e) {
      if (e.key === 'Escape' && !drawer.classList.contains('hidden')) closeDrawer();
    });
  }

  // 3. Interactive Fare & ETA Dispatch Estimator (Homepage & Pricing)
  var calcBtn = document.getElementById('calc-submit-btn');
  if (calcBtn) {
    var updateEstimate = function () {
      var zoneSel = document.getElementById('calc-zone');
      var typeSel = document.getElementById('calc-vehicle');
      var distSel = document.getElementById('calc-distance');
      var etaOut = document.getElementById('calc-eta-result');
      var priceOut = document.getElementById('calc-price-result');
      var waOut = document.getElementById('calc-wa-link');
      if (!zoneSel || !typeSel || !distSel) return;

      var eta = zoneSel.options[zoneSel.selectedIndex].getAttribute('data-eta') || '15 دقيقة';
      var base = parseInt(typeSel.value || '500', 10);
      var distAdd = parseInt(distSel.value || '0', 10);
      var low = base + distAdd;
      var high = low + 180;

      if (etaOut) etaOut.textContent = eta;
      if (priceOut) priceOut.textContent = low + ' - ' + high + ' ج.م (تقديري)';
      if (waOut) {
        var msg = 'طلب تسعير فوري لسيارة ' + typeSel.options[typeSel.selectedIndex].text + ' - المنطقة: ' + zoneSel.options[zoneSel.selectedIndex].text + ' - المسافة: ' + distSel.options[distSel.selectedIndex].text;
        waOut.href = 'https://wa.me/201041316499?text=' + encodeURIComponent(msg);
      }
    };
    calcBtn.addEventListener('click', updateEstimate);
    ['calc-zone', 'calc-vehicle', 'calc-distance'].forEach(function (id) {
      var el = document.getElementById(id);
      if (el) el.addEventListener('change', updateEstimate);
    });
    updateEstimate();
  }

  // 4. Quick WhatsApp Dispatch Form (Homepage & Contact)
  var dispatchForm = document.getElementById('quick-dispatch-form');
  if (dispatchForm) {
    dispatchForm.addEventListener('submit', function (e) {
      e.preventDefault();
      var area = (document.getElementById('qd-area') || {}).value || 'غير محدد';
      var car = (document.getElementById('qd-car') || {}).value || 'ملاكي';
      var issue = (document.getElementById('qd-issue') || {}).value || 'عطل مفاجئ';
      var phone = (document.getElementById('qd-phone') || {}).value || '';
      var msg = 'طلب ونش طوارئ عاجل من الموقع:\nالموقع: ' + area + '\nالسيارة: ' + car + '\nالحالة: ' + issue + (phone ? '\nهاتف العميل: ' + phone : '');
      window.open('https://wa.me/201041316499?text=' + encodeURIComponent(msg), '_blank', 'noopener,noreferrer');
    });
  }

  // 5. Mouse Drag-to-Scroll on Corridor Wrappers (Zero interval, 0 forced reflow!)
  ['corridor-wrap-1', 'corridor-wrap-2'].forEach(function (id) {
    var wrap = document.getElementById(id);
    if (!wrap) return;
    var isDown = false, startX = 0, scrollLeft = 0;
    wrap.addEventListener('mousedown', function (e) {
      isDown = true;
      startX = e.pageX - wrap.offsetLeft;
      scrollLeft = wrap.scrollLeft;
    });
    window.addEventListener('mouseup', function () { isDown = false; });
    wrap.addEventListener('mousemove', function (e) {
      if (!isDown) return;
      e.preventDefault();
      wrap.scrollLeft = scrollLeft - ((e.pageX - wrap.offsetLeft) - startX) * 1.3;
    });
  });

  // 6. Interactive Vehicle Spec Switcher Tabs on Homepage
  var vTabs = document.querySelectorAll('[data-vtab]');
  if (vTabs.length) {
    var vPanels = document.querySelectorAll('[data-vpanel]');
    vTabs.forEach(function (btn) {
      btn.addEventListener('click', function () {
        var target = btn.getAttribute('data-vtab');
        vTabs.forEach(function (b) {
          var active = b.getAttribute('data-vtab') === target;
          b.setAttribute('aria-selected', active ? 'true' : 'false');
          b.className = active
            ? 'px-4 py-2.5 rounded-xl text-xs sm:text-sm font-black bg-navy-950 text-amber-400 border-2 border-amber-400 shadow transition'
            : 'px-4 py-2.5 rounded-xl text-xs sm:text-sm font-extrabold bg-white text-slate-800 border border-slate-300 hover:border-sky-600 transition';
        });
        vPanels.forEach(function (p) {
          if (p.getAttribute('data-vpanel') === target) p.classList.remove('hidden');
          else p.classList.add('hidden');
        });
      });
    });
  }

  // 7. Instant Client-Side Search Filter inside /blog/ Encyclopedia Hub
  var blogSearch = document.getElementById('blog-search-input');
  if (blogSearch) {
    var sections = document.querySelectorAll('[data-blog-section]');
    var cards = document.querySelectorAll('[data-blog-card]');
    var countBadge = document.getElementById('blog-search-count');
    blogSearch.addEventListener('input', function () {
      var q = blogSearch.value.trim().toLowerCase();
      var totalVis = 0;
      if (sections.length) {
        sections.forEach(function (sec) {
          var secCards = sec.querySelectorAll('[data-blog-card]');
          var secVis = 0;
          secCards.forEach(function (c) {
            var txt = (c.getAttribute('data-search-text') || c.textContent).toLowerCase();
            var match = !q || txt.indexOf(q) !== -1;
            c.style.display = match ? '' : 'none';
            if (match) { secVis++; totalVis++; }
          });
          sec.style.display = secVis ? '' : 'none';
          var secBadge = sec.querySelector('[data-section-count]');
          if (secBadge) secBadge.textContent = secVis + ' مقال';
        });
      } else {
        cards.forEach(function (c) {
          var txt = (c.getAttribute('data-search-text') || c.textContent).toLowerCase();
          var match = !q || txt.indexOf(q) !== -1;
          c.style.display = match ? '' : 'none';
          if (match) totalVis++;
        });
      }
      if (countBadge) countBadge.textContent = totalVis + (q ? ' دليل متطابق' : ' دليل متاح');
    });
  }

  // 8. Progressive aria-expanded sync on FAQ accordions
  document.querySelectorAll('details').forEach(function (det) {
    var sum = det.querySelector('summary');
    if (!sum) return;
    sum.setAttribute('aria-expanded', det.open ? 'true' : 'false');
    det.addEventListener('toggle', function () {
      sum.setAttribute('aria-expanded', det.open ? 'true' : 'false');
    });
  });
})();
