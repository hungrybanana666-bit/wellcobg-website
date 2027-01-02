// Wellco BD — Quote-First Cart & Order Inquiry Manager (EN + বাংলা)
// Zero false purchase tracking: items remain in list until confirmed or explicitly cleared.
(function () {
  const CART_KEY = 'wellco_bd_cart_v1';

  function isBnPage() {
    return (
      window.location.pathname.includes('/bn/') ||
      (document.documentElement && (document.documentElement.lang || '').toLowerCase().startsWith('bn'))
    );
  }

  function loadCart() {
    try {
      const raw = JSON.parse(localStorage.getItem(CART_KEY) || '[]');
      if (!Array.isArray(raw)) return [];
      // Migrate legacy modes (direct_buy -> quote_request, booking_deposit -> booking_quote) and merge duplicate SKUs
      const merged = [];
      for (const item of raw) {
        if (!item || !item.id) continue;
        const normMode = item.mode === 'booking_deposit' || item.mode === 'booking_quote' ? 'booking_quote' : 'quote_request';
        const qty = Math.max(1, parseInt(item.qty || 1, 10));
        const existing = merged.find((x) => x.id === item.id);
        if (existing) {
          existing.qty += qty;
        } else {
          merged.push({
            id: item.id,
            slug: item.slug || '',
            name: item.name || item.id,
            unit_bdt: item.unit_bdt !== null && item.unit_bdt !== undefined && !isNaN(Number(item.unit_bdt)) ? Number(item.unit_bdt) : null,
            mode: normMode,
            image: item.image || '',
            qty,
          });
        }
      }
      return merged;
    } catch (e) {
      return [];
    }
  }

  function saveCart(items) {
    try { localStorage.setItem(CART_KEY, JSON.stringify(items)); } catch (e) {}
    window.dispatchEvent(new CustomEvent('wellco:cart-updated', { detail: { items } }));
    renderFloatingBadge();
  }

  function formatBDT(amount, bn) {
    if (amount === null || amount === undefined || isNaN(amount)) {
      return bn ? 'কোটেশনে নির্ধারিত' : 'Contact for Quote';
    }
    return '৳ ' + Number(amount).toLocaleString('en-BD');
  }

  window.WellcoCart = {
    getItems: loadCart,
    formatBDT,
    addItem(item) {
      const items = loadCart();
      const mode = item.mode === 'booking_deposit' || item.mode === 'booking_quote' ? 'booking_quote' : 'quote_request';
      const idx = items.findIndex((x) => x.id === item.id);
      const qty = Math.max(1, parseInt(item.qty || 1, 10));
      if (idx >= 0) {
        items[idx].qty += qty;
      } else {
        items.push({
          id: item.id,
          slug: item.slug,
          name: item.name,
          unit_bdt: item.unit_bdt !== null && item.unit_bdt !== undefined && !isNaN(Number(item.unit_bdt)) ? Number(item.unit_bdt) : null,
          mode,
          image: item.image || '',
          qty,
        });
      }
      saveCart(items);
      if (typeof window.wellcoTrack === 'function') {
        window.wellcoTrack('add_to_cart', {
          currency: 'BDT',
          value: item.unit_bdt ? Number(item.unit_bdt) * qty : 0,
          content_ids: [item.id],
          content_name: item.name,
          num_items: qty,
        });
      }
      return items;
    },
    updateQty(id, mode, qty) {
      let items = loadCart();
      const n = parseInt(qty, 10);
      if (isNaN(n) || n <= 0) {
        items = items.filter((x) => !(x.id === id && x.mode === mode));
      } else {
        items = items.map((x) => (x.id === id && x.mode === mode ? Object.assign({}, x, { qty: n }) : x));
      }
      saveCart(items);
      return items;
    },
    removeItem(id, mode) {
      const items = loadCart().filter((x) => !(x.id === id && x.mode === mode));
      saveCart(items);
      return items;
    },
    clear() {
      saveCart([]);
    },
    subtotalBDT() {
      return loadCart().reduce((sum, x) => sum + (x.unit_bdt ? x.unit_bdt * x.qty : 0), 0);
    },
    hasUnpricedItems() {
      return loadCart().some((x) => x.unit_bdt === null || x.unit_bdt === undefined);
    },
    count() {
      return loadCart().reduce((sum, x) => sum + x.qty, 0);
    },
  };

  function getCheckoutUrl() {
    return isBnPage() ? '/bn/checkout.html' : '/checkout.html';
  }

  function renderFloatingBadge() {
    const count = window.WellcoCart.count();
    let el = document.getElementById('wellco-cart-fab');
    if (count === 0 || window.location.pathname.endsWith('/checkout.html')) {
      if (el) el.style.display = 'none';
      return;
    }
    if (!el) {
      el = document.createElement('a');
      el.id = 'wellco-cart-fab';
      el.href = getCheckoutUrl();
      el.style.cssText = 'position:fixed;right:20px;bottom:84px;z-index:999;background:#0F4338;color:#fff;padding:12px 18px;border-radius:999px;font-weight:600;font-size:14px;text-decoration:none;box-shadow:0 10px 28px rgba(15,67,56,.32);display:flex;align-items:center;gap:8px;';
      document.body.appendChild(el);
    }
    const bn = isBnPage();
    const sub = window.WellcoCart.subtotalBDT();
    el.style.display = 'flex';
    const label = bn ? 'কোটেশন তালিকা' : 'Quote Request';
    el.textContent = `${label} (${count})` + (sub > 0 ? ` · ৳ ${sub.toLocaleString('en-BD')}` : '');
  }

  // Shared EN + Bangla Quote/Order Inquiry Page Controller (eliminates DOMContentLoaded race conditions)
  window.WellcoInitCheckout = function () {
    const box = document.getElementById('checkout-cart-items');
    const totalEl = document.getElementById('checkout-total');
    const form = document.getElementById('wellco-checkout-form');
    if (!box || !form || form.dataset.checkoutInit) return;
    form.dataset.checkoutInit = '1';

    const bn = isBnPage();
    const email = (window.WELLCO_TRACKING && window.WELLCO_TRACKING.inquiryEmail) || 'solarwellbd@gmail.com';
    const waNum = (window.WELLCO_TRACKING && window.WELLCO_TRACKING.whatsappNumber) || '8801352424213';

    function esc(s) {
      return String(s || '').replace(/&/g, '&amp;').replace(/</g, '&lt;').replace(/>/g, '&gt;').replace(/"/g, '&quot;');
    }

    function renderSummary() {
      const items = window.WellcoCart.getItems();
      if (!items.length) {
        box.innerHTML = bn
          ? '<p style="color:#475569;">আপনার কোটেশন তালিকা খালি। <a href="/bn/products.html" style="color:#0F4338;font-weight:600;">সোলার প্রোডাক্ট দেখুন &rarr;</a></p>'
          : '<p style="color:#475569;">Your quote request list is empty. <a href="/products.html" style="color:#0F4338;font-weight:600;">Browse Solar Products &rarr;</a></p>';
        if (totalEl) totalEl.textContent = bn ? 'আইটেম যোগ করুন' : 'No items selected';
        return;
      }

      box.innerHTML = items.map((x) => {
        const modeLabel = x.mode === 'booking_quote' || x.mode === 'booking_deposit'
          ? (bn ? 'সাইট সার্ভে ও বুকিং কোটেশন' : 'Booking Quotation')
          : (bn ? 'সরাসরি কোটেশন' : 'Quote Request');
        const linePrice = x.unit_bdt
          ? '৳ ' + (x.unit_bdt * x.qty).toLocaleString('en-BD')
          : (bn ? 'কোটেশনে নির্ধারিত' : 'Confirmed on Quote');
        return `
          <div style="display:flex;justify-content:space-between;align-items:center;gap:12px;padding:12px 0;border-bottom:1px solid #e2e8f0;">
            <div style="flex:1;min-width:0;">
              <strong style="display:block;font-size:14.5px;color:#0f172a;">${esc(x.name)}</strong>
              <small style="color:#64748b;">SKU: ${esc(x.id)} · ${modeLabel}</small>
              <div style="display:flex;align-items:center;gap:8px;margin-top:8px;">
                <button type="button" data-cart-dec="${esc(x.id)}" data-cart-mode="${esc(x.mode)}" aria-label="${bn ? 'পরিমাণ কমান' : 'Decrease quantity'}" style="width:28px;height:28px;border:1px solid #cbd5e1;border-radius:6px;background:#fff;cursor:pointer;font-weight:700;">−</button>
                <span style="min-width:24px;text-align:center;font-weight:600;font-size:14px;">${x.qty}</span>
                <button type="button" data-cart-inc="${esc(x.id)}" data-cart-mode="${esc(x.mode)}" aria-label="${bn ? 'পরিমাণ বাড়ান' : 'Increase quantity'}" style="width:28px;height:28px;border:1px solid #cbd5e1;border-radius:6px;background:#fff;cursor:pointer;font-weight:700;">+</button>
                <button type="button" data-cart-rm="${esc(x.id)}" data-cart-mode="${esc(x.mode)}" style="margin-left:8px;border:none;background:none;color:#b91c1c;font-size:12.5px;cursor:pointer;text-decoration:underline;">${bn ? 'মুছুন' : 'Remove'}</button>
              </div>
            </div>
            <div style="font-weight:700;font-size:14px;color:#0F4338;text-align:right;white-space:nowrap;">${linePrice}</div>
          </div>`;
      }).join('') + `
        <div style="margin-top:10px;text-align:right;">
          <button type="button" id="wellco-clear-cart-btn" style="border:none;background:none;color:#64748b;font-size:12.5px;cursor:pointer;text-decoration:underline;">${bn ? 'তালিকা খালি করুন' : 'Clear quote list'}</button>
        </div>`;

      box.querySelectorAll('[data-cart-dec]').forEach((b) => {
        b.addEventListener('click', () => {
          const cur = window.WellcoCart.getItems().find((i) => i.id === b.dataset.cartDec && i.mode === b.dataset.cartMode);
          if (cur) window.WellcoCart.updateQty(cur.id, cur.mode, cur.qty - 1);
        });
      });
      box.querySelectorAll('[data-cart-inc]').forEach((b) => {
        b.addEventListener('click', () => {
          const cur = window.WellcoCart.getItems().find((i) => i.id === b.dataset.cartInc && i.mode === b.dataset.cartMode);
          if (cur) window.WellcoCart.updateQty(cur.id, cur.mode, cur.qty + 1);
        });
      });
      box.querySelectorAll('[data-cart-rm]').forEach((b) => {
        b.addEventListener('click', () => window.WellcoCart.removeItem(b.dataset.cartRm, b.dataset.cartMode));
      });
      const clearBtn = document.getElementById('wellco-clear-cart-btn');
      if (clearBtn) clearBtn.addEventListener('click', () => window.WellcoCart.clear());

      const sub = window.WellcoCart.subtotalBDT();
      const hasUnpriced = window.WellcoCart.hasUnpricedItems();
      if (totalEl) {
        if (sub > 0 && !hasUnpriced) {
          totalEl.textContent = '৳ ' + sub.toLocaleString('en-BD');
        } else if (sub > 0 && hasUnpriced) {
          totalEl.textContent = (bn ? '৳ ' + sub.toLocaleString('en-BD') + ' + কোটেশন আইটেম' : '৳ ' + sub.toLocaleString('en-BD') + ' + Quoted Items');
        } else {
          totalEl.textContent = bn ? 'আনুষ্ঠানিক কোটেশনে নির্ধারিত' : 'Confirmed on Formal Quotation';
        }
      }
    }

    renderSummary();
    window.addEventListener('wellco:cart-updated', renderSummary);

    const pmSel = document.getElementById('payment-method-select');
    const bankBox = document.getElementById('bank-transfer-box');
    if (pmSel && bankBox) {
      const syncBankBox = () => {
        const isBank = pmSel.value === 'bank_transfer';
        bankBox.style.borderColor = isBank ? '#0F4338' : '#d6d6dc';
        bankBox.style.background = isBank ? '#f0fdf4' : '#f8fafc';
      };
      pmSel.addEventListener('change', syncBankBox);
      syncBankBox();
    }

    form.addEventListener('submit', async (e) => {
      e.preventDefault();
      const items = window.WellcoCart.getItems();
      const statusEl = document.getElementById('checkout-status');
      const submitBtn = form.querySelector('button[type="submit"]');

      if (!items.length) {
        if (statusEl) {
          statusEl.className = 'qf-status qf-err';
          statusEl.textContent = bn
            ? 'অনুগ্রহ করে প্রথমে প্রোডাক্ট ক্যাটালগ থেকে কমপক্ষে একটি আইটেম যোগ করুন।'
            : 'Please add at least one product from the catalog first.';
        }
        return;
      }

      const fd = new FormData(form);
      const name = String(fd.get('name') || '').trim();
      const phone = String(fd.get('phone') || '').trim();
      const buyerEmail = String(fd.get('email') || '').trim();
      const district = String(fd.get('district') || '').trim();
      const address = String(fd.get('address') || '').trim();
      const paymentMethod = String(fd.get('payment_method') || 'bank_transfer').trim();
      const notes = String(fd.get('notes') || '').trim();

      if (!name || !phone || !address) {
        if (statusEl) {
          statusEl.className = 'qf-status qf-err';
          statusEl.textContent = bn
            ? 'অনুগ্রহ করে আপনার নাম, ফোন নম্বর এবং ডেলিভারি/সাইটের ঠিকানা পূরণ করুন।'
            : 'Please enter your name, phone number, and delivery/site address.';
        }
        return;
      }

      const d = new Date();
      const ymd = `${d.getFullYear()}${String(d.getMonth() + 1).padStart(2, '0')}${String(d.getDate()).padStart(2, '0')}`;
      const inquiryId = `WBD-INQ-${ymd}-${Math.floor(1000 + Math.random() * 9000)}`;

      if (submitBtn) {
        submitBtn.disabled = true;
        submitBtn.dataset.orig = submitBtn.textContent;
        submitBtn.textContent = bn ? 'কোটেশন রিকোয়েস্ট পাঠানো হচ্ছে...' : 'Preparing Inquiry...';
      }

      const itemSummary = items.map((x) => `${x.name} (${x.id}) x${x.qty}`).join(' | ');
      let relayOk = false;
      try {
        const resp = await fetch(`https://formsubmit.co/ajax/${encodeURIComponent(email)}`, {
          method: 'POST',
          headers: { 'Content-Type': 'application/json', Accept: 'application/json' },
          body: JSON.stringify({
            inquiry_reference: inquiryId,
            customer_name: name,
            customer_phone: phone,
            customer_email: buyerEmail || 'Not provided',
            district,
            address,
            preferred_payment_method: paymentMethod,
            requested_items: itemSummary,
            notes: notes || 'None',
            landing_page: window.location.href,
            _subject: `[${inquiryId}] Product Quote Inquiry — ${name} (${district})`,
            _template: 'table',
            _captcha: 'false',
          }),
        });
        relayOk = resp.ok;
      } catch (err) {
        relayOk = false;
      }

      // Honest analytics: NEVER fire 'purchase' without verified backend payment; only count delivered inquiries as leads
      if (typeof window.wellcoTrack === 'function') {
        window.wellcoTrack(relayOk ? 'order_inquiry_delivered' : 'order_inquiry_delivery_failed', {
          inquiry_id: inquiryId,
          relay_delivered: relayOk,
          num_items: window.WellcoCart.count(),
          district,
          payment_preference: paymentMethod,
        });
      }

      const lines = items.map((x) => `• ${x.name} (${x.id}) × ${x.qty}`).join('\n');
      const msg = bn
        ? `আসসালামু আলাইকুম Wellco BD, আমি প্রোডাক্ট কোটেশন ও অর্ডার কনফার্মেশনের জন্য অনুরোধ পাঠিয়েছি (${inquiryId}):\n${lines}\n• নাম: ${name}\n• ফোন: ${phone}\n• ঠিকানা: ${address}, ${district}\n• পেমেন্ট পছন্দ: ${paymentMethod}${notes ? '\n• নোট: ' + notes : ''}\nঅনুগ্রহ করে চূড়ান্ত BDT দাম ও প্রোফরমা ইনভয়েস নিশ্চিত করুন।`
        : `Hello Wellco BD, I prepared a product quote & order confirmation request (${inquiryId}):\n${lines}\n• Name: ${name}\n• Phone: ${phone}\n• Address: ${address}, ${district}\n• Preferred Payment: ${paymentMethod}${notes ? '\n• Notes: ' + notes : ''}\nPlease confirm final BDT pricing and issue a formal Proforma Invoice.`;
      const waUrl = `https://wa.me/${waNum}?text=${encodeURIComponent(msg)}`;

      if (statusEl) {
        statusEl.setAttribute('aria-live', 'polite');
        if (relayOk) {
          statusEl.className = 'qf-status qf-ok';
          statusEl.innerHTML = bn
            ? `<strong>ইনকোয়ারি প্রস্তুত (${inquiryId}) — কনফার্মেশনের অপেক্ষায়।</strong> আপনার অনুরোধ আমাদের ঢাকা টিমের কাছে পাঠানো হয়েছে (কোনো পেমেন্ট কাটা হয়নি)। দ্রুত চূড়ান্ত দাম ও ইনভয়েস পেতে হোয়াটসঅ্যাপে পাঠান: <a href="${waUrl}" target="_blank" rel="noopener" style="color:inherit;text-decoration:underline;font-weight:700;">হোয়াটসঅ্যাপ খুলুন (+880 1352-424213) →</a>`
            : `<strong>Inquiry Prepared (${inquiryId}) — Awaiting Confirmation.</strong> Your request has been sent to our Dhaka desk (no payment has been charged). Send directly on WhatsApp for fastest BDT quote confirmation: <a href="${waUrl}" target="_blank" rel="noopener" style="color:inherit;text-decoration:underline;font-weight:700;">Open WhatsApp (+880 1352-424213) →</a>`;
        } else {
          statusEl.className = 'qf-status qf-err';
          statusEl.innerHTML = bn
            ? `<strong>রেফারেন্স ${inquiryId} তৈরি হয়েছে</strong>, তবে ইমেইল রিলে নিশ্চিত হয়নি। আপনার তালিকা নিরাপদ আছে — সরাসরি হোয়াটসঅ্যাপে পাঠিয়ে নিশ্চিত করুন: <a href="${waUrl}" target="_blank" rel="noopener" style="color:inherit;text-decoration:underline;font-weight:700;">হোয়াটসঅ্যাপে পাঠান (+880 1352-424213) →</a>`
            : `<strong>Reference ${inquiryId} prepared</strong>, but the email relay did not confirm delivery. Your selected items remain saved below — please send your request directly via WhatsApp: <a href="${waUrl}" target="_blank" rel="noopener" style="color:inherit;text-decoration:underline;font-weight:700;">Send on WhatsApp (+880 1352-424213) →</a>`;
        }
      }

      if (submitBtn) {
        submitBtn.disabled = false;
        submitBtn.textContent = submitBtn.dataset.orig || (bn ? 'কোটেশন কনফার্মেশন অনুরোধ পাঠান' : 'Request Order Confirmation');
      }
    });
  };

  function boot() {
    renderFloatingBadge();
    window.WellcoInitCheckout();
  }

  if (document.readyState === 'loading') {
    document.addEventListener('DOMContentLoaded', boot);
  } else {
    boot();
  }
})();
