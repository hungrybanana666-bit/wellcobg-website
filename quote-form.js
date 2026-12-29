// Wellco BD — $0/mo Quick Quote Form Handler (FormSubmit AJAX -> solarwell@gmail.com + WhatsApp handoff)
(function () {
  document.addEventListener('DOMContentLoaded', () => {
    document.querySelectorAll('form[data-wellco-quote]').forEach((form) => {
      const statusEl = form.querySelector('[data-form-status]');
      const submitBtn = form.querySelector('button[type="submit"]');

      // Populate hidden UTM fields if present
      const utms = (window.wellcoGetUtms ? window.wellcoGetUtms() : {});
      ['utm_source', 'utm_medium', 'utm_campaign', 'utm_content'].forEach((k) => {
        const inp = form.querySelector(`input[name="${k}"]`);
        if (inp && utms[k]) inp.value = utms[k];
      });
      const pageInp = form.querySelector('input[name="landing_page"]');
      if (pageInp) pageInp.value = window.location.href;

      form.addEventListener('submit', async (e) => {
        e.preventDefault();
        const email = (window.WELLCO_TRACKING && window.WELLCO_TRACKING.inquiryEmail) || 'solarwellbd@gmail.com';
        const waNum = (window.WELLCO_TRACKING && window.WELLCO_TRACKING.whatsappNumber) || '8801352424213';

        const fd = new FormData(form);
        const name = (fd.get('name') || '').toString().trim();
        const phone = (fd.get('phone') || '').toString().trim();
        const city = (fd.get('city') || '').toString().trim();
        const projectType = (fd.get('project_type') || '').toString().trim();
        const capacity = (fd.get('capacity') || '').toString().trim();
        const notes = (fd.get('notes') || '').toString().trim();

        if (!name || !phone) {
          if (statusEl) {
            statusEl.textContent = 'Please enter your name and WhatsApp/phone number.';
            statusEl.className = 'qf-status qf-err';
          }
          return;
        }

        if (submitBtn) {
          submitBtn.disabled = true;
          submitBtn.dataset.orig = submitBtn.textContent;
          submitBtn.textContent = 'Sending Request...';
        }

        const payload = {
          name,
          phone,
          city,
          project_type: projectType,
          capacity_or_bill: capacity,
          notes,
          landing_page: window.location.href,
          utm_source: utms.utm_source || 'direct',
          utm_medium: utms.utm_medium || '',
          utm_campaign: utms.utm_campaign || '',
          _subject: `[Wellco BD Lead] ${projectType || 'Solar Inquiry'} — ${name} (${city || 'BD'})`,
          _template: 'table',
          _captcha: 'false',
        };

        try {
          const resp = await fetch(`https://formsubmit.co/ajax/${encodeURIComponent(email)}`, {
            method: 'POST',
            headers: { 'Content-Type': 'application/json', Accept: 'application/json' },
            body: JSON.stringify(payload),
          });
          if (!resp.ok) throw new Error('HTTP ' + resp.status);
        } catch (err) {
          // Even if network/relay is blocked in a region, never lose the lead — offer instant WhatsApp handoff
          console.warn('FormSubmit relay note:', err);
        }

        if (typeof window.wellcoTrack === 'function') {
          window.wellcoTrack('quote_form_submit', {
            project_type: projectType || 'general',
            city: city || 'unknown',
          });
        }

        const utmTag = (window.wellcoGetUtmTag ? window.wellcoGetUtmTag() : '');
        const waMsg = `Hello Wellco BD, I just submitted a quote request:\n• Name: ${name}\n• Phone: ${phone}\n• City: ${city}\n• Project: ${projectType}\n• Bill / Size: ${capacity}\n• Notes: ${notes}${utmTag ? '\n' + utmTag : ''}`;
        const waUrl = `https://wa.me/${waNum}?text=${encodeURIComponent(waMsg)}`;

        if (statusEl) {
          statusEl.className = 'qf-status qf-ok';
          statusEl.innerHTML = `Thank you, <strong>${name.replace(/</g, '&lt;')}</strong>! Your inquiry has been recorded. For the fastest Dhaka engineer response, continue on WhatsApp now: <a href="${waUrl}" target="_blank" rel="noopener" style="color:inherit;text-decoration:underline;font-weight:700;">Open WhatsApp (+880 1352-424213) →</a>`;
        }
        if (submitBtn) {
          submitBtn.disabled = false;
          submitBtn.textContent = submitBtn.dataset.orig || 'Request Free Quote →';
        }
        form.reset();
      });
    });
  });
})();
