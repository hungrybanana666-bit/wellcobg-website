// Wellco BD — Unified Analytics, Pixel, Privacy Opt-Out & UTM Attribution Engine
// Respects user privacy opt-out (localStorage wellco_tracking_optout) and never fires unverified Purchase events.
(function () {
  window.WELLCO_TRACKING = {
    ga4Id: 'G-017CZB4P4Q',
    metaPixelId: '1494747855446376',
    tiktokPixelId: '',
    whatsappNumber: '8801352424213',
    inquiryEmail: 'solarwellbd@gmail.com',
  };

  const CFG = window.WELLCO_TRACKING;
  const OPTOUT_KEY = 'wellco_tracking_optout';

  function isOptedOut() {
    try {
      if (localStorage.getItem(OPTOUT_KEY) === '1') return true;
    } catch (e) {}
    return false;
  }

  window.wellcoIsTrackingOptedOut = isOptedOut;
  window.wellcoSetTrackingOptOut = function (optOut) {
    try {
      if (optOut) localStorage.setItem(OPTOUT_KEY, '1');
      else localStorage.removeItem(OPTOUT_KEY);
    } catch (e) {}
    if (CFG.ga4Id) window['ga-disable-' + CFG.ga4Id] = !!optOut;
  };

  if (isOptedOut() && CFG.ga4Id) {
    window['ga-disable-' + CFG.ga4Id] = true;
  }

  // 1. Capture & persist UTM parameters across pages in sessionStorage
  const UTM_KEYS = ['utm_source', 'utm_medium', 'utm_campaign', 'utm_content', 'utm_term'];
  const params = new URLSearchParams(window.location.search);
  let stored = {};
  try { stored = JSON.parse(sessionStorage.getItem('wellco_utms') || '{}'); } catch (e) {}
  let changed = false;
  UTM_KEYS.forEach((k) => {
    const v = params.get(k);
    if (v) {
      stored[k] = v;
      changed = true;
    }
  });
  if (changed) {
    try { sessionStorage.setItem('wellco_utms', JSON.stringify(stored)); } catch (e) {}
  }

  window.wellcoGetUtms = function () {
    return Object.assign({}, stored);
  };

  window.wellcoGetUtmTag = function () {
    if (!stored.utm_source && !stored.utm_medium) return '';
    return `[Ref: ${stored.utm_source || 'web'}/${stored.utm_medium || 'organic'}${stored.utm_campaign ? '/' + stored.utm_campaign : ''}]`;
  };

  // 2. Queue GA4 dataLayer immediately, inject gtag.js on first interaction or idle (unless opted out)
  let gaInjected = false;
  if (CFG.ga4Id && !isOptedOut()) {
    window.dataLayer = window.dataLayer || [];
    window.gtag = function () { window.dataLayer.push(arguments); };
    window.gtag('js', new Date());
    window.gtag('config', CFG.ga4Id, { send_page_view: true });
  }

  function injectAnalyticsScripts() {
    if (gaInjected || isOptedOut()) return;
    gaInjected = true;

    if (CFG.ga4Id) {
      const s = document.createElement('script');
      s.async = true;
      s.src = 'https://www.googletagmanager.com/gtag/js?id=' + encodeURIComponent(CFG.ga4Id);
      document.head.appendChild(s);
    }

    if (CFG.metaPixelId) {
      !(function (f, b, e, v, n, t, s) {
        if (f.fbq) return;
        n = f.fbq = function () { n.callMethod ? n.callMethod.apply(n, arguments) : n.queue.push(arguments); };
        if (!f._fbq) f._fbq = n;
        n.push = n; n.loaded = !0; n.version = '2.0'; n.queue = [];
        t = b.createElement(e); t.async = !0; t.src = v;
        s = b.getElementsByTagName(e)[0]; s.parentNode.insertBefore(t, s);
      })(window, document, 'script', 'https://connect.facebook.net/en_US/fbevents.js');
      window.fbq('init', CFG.metaPixelId);
      window.fbq('track', 'PageView');
    }

    if (CFG.tiktokPixelId) {
      !(function (w, d, t) {
        w.TiktokAnalyticsObject = t;
        var ttq = (w[t] = w[t] || []);
        ttq.methods = ['page', 'track', 'identify', 'instances', 'debug', 'on', 'off', 'once', 'ready', 'alias', 'group', 'enableCookie', 'disableCookie'];
        ttq.setAndDefer = function (t, e) { t[e] = function () { t.push([e].concat(Array.prototype.slice.call(arguments, 0))); }; };
        for (var i = 0; i < ttq.methods.length; i++) ttq.setAndDefer(ttq, ttq.methods[i]);
        ttq.load = function (e) {
          var i = 'https://analytics.tiktok.com/i18n/pixel/events.js';
          ttq._i = ttq._i || {}; ttq._i[e] = []; ttq._i[e]._u = i;
          var o = d.createElement('script'); o.type = 'text/javascript'; o.async = !0; o.src = i + '?sdkid=' + e + '&lib=' + t;
          var a = d.getElementsByTagName('script')[0]; a.parentNode.insertBefore(o, a);
        };
        ttq.load(CFG.tiktokPixelId);
        ttq.page();
      })(window, document, 'ttq');
    }
  }

  ['scroll', 'click', 'keydown', 'touchstart', 'pointerdown'].forEach((evt) => {
    window.addEventListener(evt, injectAnalyticsScripts, { passive: true, once: true });
  });
  window.addEventListener('load', () => {
    setTimeout(() => {
      if ('requestIdleCallback' in window) {
        requestIdleCallback(injectAnalyticsScripts, { timeout: 2000 });
      } else {
        injectAnalyticsScripts();
      }
    }, 5500);
  }, { once: true });

  // 3. Unified Honest Conversion Event Dispatcher
  window.wellcoTrack = function (eventName, extra) {
    if (isOptedOut()) return;
    injectAnalyticsScripts();
    const payload = Object.assign({ page_path: window.location.pathname }, stored, extra || {});

    if (typeof window.gtag === 'function') {
      window.gtag('event', eventName, payload);
      if (eventName === 'whatsapp_click' || eventName === 'rfq_delivered' || eventName === 'order_inquiry_delivered') {
        window.gtag('event', 'generate_lead', Object.assign({ lead_method: eventName }, payload));
      }
    }

    if (typeof window.fbq === 'function') {
      if (eventName === 'whatsapp_click') {
        window.fbq('track', 'Contact', payload);
      } else if (eventName === 'rfq_delivered' || eventName === 'order_inquiry_delivered') {
        window.fbq('track', 'Lead', payload);
      } else if (eventName === 'roi_calculator_complete' || eventName === 'file_download' || eventName === 'view_item') {
        window.fbq('track', 'ViewContent', payload);
      } else if (eventName === 'add_to_cart') {
        window.fbq('track', 'AddToCart', payload);
      } else if (eventName === 'begin_checkout') {
        window.fbq('track', 'InitiateCheckout', payload);
      } else if (eventName === 'purchase' && payload.verified_backend === true) {
        window.fbq('track', 'Purchase', payload);
      }
    }

    if (window.ttq && typeof window.ttq.track === 'function') {
      if (eventName === 'whatsapp_click') window.ttq.track('Contact', payload);
      else if (eventName === 'rfq_delivered' || eventName === 'order_inquiry_delivered') window.ttq.track('SubmitForm', payload);
      else if (eventName === 'roi_calculator_complete') window.ttq.track('ViewContent', payload);
    }
  };

  // 4. Auto-instrument WhatsApp links & PDF downloads + append UTM attribution
  document.addEventListener('click', function (e) {
    const a = e.target.closest('a[href]');
    if (!a) return;
    const href = a.getAttribute('href') || '';

    if (href.includes('wa.me/')) {
      const tag = window.wellcoGetUtmTag();
      if (tag && !href.includes(encodeURIComponent(tag)) && !href.includes('Ref%3A')) {
        const sep = href.includes('text=') ? '%20' : (href.includes('?') ? '&text=' : '?text=');
        a.setAttribute('href', href + sep + encodeURIComponent(tag));
      }
      window.wellcoTrack('whatsapp_click', {
        link_text: (a.textContent || '').trim().slice(0, 60),
      });
    } else if (href.toLowerCase().endsWith('.pdf')) {
      window.wellcoTrack('file_download', {
        file_name: href.split('/').pop(),
      });
    }
  });
})();
