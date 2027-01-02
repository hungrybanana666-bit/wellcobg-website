// Wellco BD — Lightweight Zero-Framework Cart & E-Commerce Attribution (< 6 KB)
(function () {
  const CART_KEY = 'wellco_bd_cart_v1';

  function loadCart() {
    try {
      const raw = JSON.parse(localStorage.getItem(CART_KEY) || '[]');
      return Array.isArray(raw) ? raw : [];
    } catch (e) {
      return [];
    }
  }

  function saveCart(items) {
    try { localStorage.setItem(CART_KEY, JSON.stringify(items)); } catch (e) {}
    window.dispatchEvent(new CustomEvent('wellco:cart-updated', { detail: { items } }));
    renderFloatingBadge();
  }

  function formatBDT(amount) {
    if (amount === null || amount === undefined || isNaN(amount)) return 'Price on Request';
    return '৳ ' + Number(amount).toLocaleString('en-BD');
  }

  window.WellcoCart = {
    getItems: loadCart,
    formatBDT,
    addItem(item) {
      const items = loadCart();
      const idx = items.findIndex((x) => x.id === item.id && x.mode === (item.mode || 'direct_buy'));
      const qty = Math.max(1, parseInt(item.qty || 1, 10));
      if (idx >= 0) {
        items[idx].qty += qty;
      } else {
        items.push({
          id: item.id,
          slug: item.slug,
          name: item.name,
          unit_bdt: item.unit_bdt !== null && item.unit_bdt !== undefined ? Number(item.unit_bdt) : null,
          mode: item.mode || 'direct_buy',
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
      if (n <= 0) {
        items = items.filter((x) => !(x.id === id && x.mode === mode));
      } else {
        items = items.map((x) => (x.id === id && x.mode === mode ? Object.assign({}, x, { qty: n }) : x));
      }
      saveCart(items);
      return items;
    },
    clear() {
      saveCart([]);
    },
    subtotalBDT() {
      return loadCart().reduce((sum, x) => sum + (x.unit_bdt ? x.unit_bdt * x.qty : 0), 0);
    },
    count() {
      return loadCart().reduce((sum, x) => sum + x.qty, 0);
    },
  };

  function renderFloatingBadge() {
    const count = window.WellcoCart.count();
    let el = document.getElementById('wellco-cart-fab');
    if (count === 0) {
      if (el) el.style.display = 'none';
      return;
    }
    if (!el) {
      el = document.createElement('a');
      el.id = 'wellco-cart-fab';
      const isBn = window.location.pathname.includes('/bn/');
      const depth = window.location.pathname.split('/').filter(Boolean).length;
      const prefix = depth >= 2 ? '../' : '';
      el.href = isBn ? (window.location.pathname.includes('/bn/products/') ? '../checkout.html' : 'checkout.html') : (prefix + 'checkout.html');
      el.style.cssText = 'position:fixed;right:20px;bottom:22px;z-index:999;background:#0F4338;color:#fff;padding:12px 18px;border-radius:999px;font-weight:600;font-size:14px;text-decoration:none;box-shadow:0 10px 28px rgba(15,67,56,.32);display:flex;align-items:center;gap:8px;';
      document.body.appendChild(el);
    }
    const isBn = window.location.pathname.includes('/bn/');
    const sub = window.WellcoCart.subtotalBDT();
    el.style.display = 'flex';
    el.textContent = (isBn ? 'কার্ট' : 'Cart') + ` (${count})` + (sub > 0 ? ` · ৳ ${sub.toLocaleString('en-BD')}` : '');
  }

  document.addEventListener('DOMContentLoaded', renderFloatingBadge);
})();
