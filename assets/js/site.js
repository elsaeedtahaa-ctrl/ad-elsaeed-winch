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
      var base = parseInt(typeSel.value || '550', 10);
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

  // 5. Smooth Drag + Auto-Scroll Corridor Carousel (Zero Scrollbar)
  var track = document.getElementById('corridor-track');
  if (track) {
    var isDown = false;
    var startX = 0;
    var scrollLeft = 0;
    var paused = false;

    track.addEventListener('mousedown', function (e) {
      isDown = true;
      paused = true;
      startX = e.pageX - track.offsetLeft;
      scrollLeft = track.scrollLeft;
    });
    window.addEventListener('mouseup', function () {
      if (isDown) { isDown = false; setTimeout(function () { paused = false; }, 1200); }
    });
    track.addEventListener('mousemove', function (e) {
      if (!isDown) return;
      e.preventDefault();
      var x = e.pageX - track.offsetLeft;
      track.scrollLeft = scrollLeft - (x - startX) * 1.4;
    });
    track.addEventListener('mouseenter', function () { paused = true; });
    track.addEventListener('mouseleave', function () { paused = false; });
    track.addEventListener('touchstart', function () { paused = true; }, { passive: true });
    track.addEventListener('touchend', function () { setTimeout(function () { paused = false; }, 2000); }, { passive: true });

    var reduceMotion = window.matchMedia && window.matchMedia('(prefers-reduced-motion: reduce)').matches;
    if (!reduceMotion) {
      setInterval(function () {
        if (paused || document.hidden) return;
        // RTL scrollLeft decreases cleanly
        if (Math.abs(track.scrollLeft) >= track.scrollWidth - track.clientWidth - 20) {
          track.scrollTo({ left: 0, behavior: 'smooth' });
        } else {
          track.scrollLeft -= 1.2;
        }
      }, 28);
    }
  }

  // 6. Progressive aria-expanded sync on FAQ accordions
  document.querySelectorAll('details').forEach(function (det) {
    var sum = det.querySelector('summary');
    if (!sum) return;
    sum.setAttribute('aria-expanded', det.open ? 'true' : 'false');
    det.addEventListener('toggle', function () {
      sum.setAttribute('aria-expanded', det.open ? 'true' : 'false');
    });
  });
})();
