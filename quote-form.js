// Wellco BD — Formal Industrial RFQ & Site Survey Form Handler (EN + বাংলা)
// Honest conversion tracking: fires rfq_submission_attempted, rfq_delivered (only on HTTP 2xx), or rfq_delivery_failed.
(function () {
  function isBnPage() {
    return (
      window.location.pathname.includes('/bn/') ||
      (document.documentElement && (document.documentElement.lang || '').toLowerCase().startsWith('bn'))
    );
  }

  function makeRfqRef() {
    const d = new Date();
    const ymd = `${d.getFullYear()}${String(d.getMonth() + 1).padStart(2, '0')}${String(d.getDate()).padStart(2, '0')}`;
    const rand = Math.floor(1000 + Math.random() * 9000);
    return `WBD-RFQ-${ymd}-${rand}`;
  }

  function boot() {
    const bn = isBnPage();
    document.querySelectorAll('form[data-wellco-quote]').forEach((form) => {
      if (form.dataset.rfqInit) return;
      form.dataset.rfqInit = '1';

      const statusEl = form.querySelector('[data-form-status]');
      const submitBtn = form.querySelector('button[type="submit"]');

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
        const company = (fd.get('company') || '').toString().trim();
        const role = (fd.get('role') || '').toString().trim();
        const buyerEmail = (fd.get('email') || '').toString().trim();
        const phone = (fd.get('phone') || '').toString().trim();
        const city = (fd.get('city') || '').toString().trim();
        const projectType = (fd.get('project_type') || '').toString().trim();
        const capacity = (fd.get('capacity') || '').toString().trim();
        const roofInfo = (fd.get('roof_info') || '').toString().trim();
        const timeline = (fd.get('timeline') || '').toString().trim();
        const notes = (fd.get('notes') || '').toString().trim();

        if (!name || !phone) {
          if (statusEl) {
            statusEl.textContent = bn
              ? 'অনুগ্রহ করে আপনার নাম এবং হোয়াটসঅ্যাপ/ফোন নম্বর লিখুন।'
              : 'Please enter your name and WhatsApp/phone number.';
            statusEl.className = 'qf-status qf-err';
          }
          return;
        }

        const rfqRef = makeRfqRef();

        if (submitBtn) {
          submitBtn.disabled = true;
          submitBtn.dataset.orig = submitBtn.textContent;
          submitBtn.textContent = bn ? 'RFQ পাঠানো হচ্ছে...' : 'Submitting RFQ...';
        }

        if (typeof window.wellcoTrack === 'function') {
          window.wellcoTrack('rfq_submission_attempted', {
            rfq_ref: rfqRef,
            project_type: projectType || 'general',
            city: city || 'unknown',
          });
        }

        const payload = {
          rfq_reference: rfqRef,
          name,
          company: company || 'Not specified',
          role: role || 'Not specified',
          corporate_email: buyerEmail || 'Not provided',
          phone,
          city,
          project_type: projectType,
          capacity_or_bill: capacity,
          roof_type_and_area: roofInfo || 'Not specified',
          target_timeline: timeline || 'Not specified',
          notes,
          landing_page: window.location.href,
          utm_source: utms.utm_source || 'direct',
          utm_medium: utms.utm_medium || '',
          utm_campaign: utms.utm_campaign || '',
          _subject: `[${rfqRef}] ${projectType || 'Solar RFQ'} — ${company || name} (${city || 'BD'})`,
          _template: 'table',
          _captcha: 'false',
        };

        let relayOk = false;
        try {
          const resp = await fetch(`https://formsubmit.co/ajax/${encodeURIComponent(email)}`, {
            method: 'POST',
            headers: { 'Content-Type': 'application/json', Accept: 'application/json' },
            body: JSON.stringify(payload),
          });
          relayOk = resp.ok;
          if (!resp.ok) console.warn('FormSubmit relay status:', resp.status);
        } catch (err) {
          console.warn('FormSubmit relay note:', err);
        }

        if (typeof window.wellcoTrack === 'function') {
          if (relayOk) {
            window.wellcoTrack('rfq_delivered', {
              rfq_ref: rfqRef,
              project_type: projectType || 'general',
              city: city || 'unknown',
            });
            window.wellcoTrack('quote_form_submit', {
              rfq_ref: rfqRef,
              project_type: projectType || 'general',
              city: city || 'unknown',
            });
          } else {
            window.wellcoTrack('rfq_delivery_failed', {
              rfq_ref: rfqRef,
              project_type: projectType || 'general',
              city: city || 'unknown',
            });
          }
        }

        const utmTag = (window.wellcoGetUtmTag ? window.wellcoGetUtmTag() : '');
        const waLines = bn
          ? [
              `আসসালামু আলাইকুম Wellco BD, আমি একটি আনুষ্ঠানিক RFQ পাঠিয়েছি (${rfqRef}):`,
              `• নাম: ${name}${role ? ' (' + role + ')' : ''}`,
              company ? `• কোম্পানি/কারখানা: ${company}` : '',
              buyerEmail ? `• ইমেইল: ${buyerEmail}` : '',
              `• ফোন: ${phone}`,
              city ? `• অবস্থান: ${city}` : '',
              projectType ? `• প্রকল্পের ধরন: ${projectType}` : '',
              capacity ? `• লোড / বিল / সাইজ: ${capacity}` : '',
              roofInfo ? `• ছাদের তথ্য: ${roofInfo}` : '',
              timeline ? `• সম্ভাব্য সময়সীমা: ${timeline}` : '',
              notes ? `• অতিরিক্ত তথ্য: ${notes}` : '',
              utmTag,
            ].filter(Boolean).join('\n')
          : [
              `Hello Wellco BD, I submitted a formal RFQ (${rfqRef}):`,
              `• Contact: ${name}${role ? ' (' + role + ')' : ''}`,
              company ? `• Company/Factory: ${company}` : '',
              buyerEmail ? `• Email: ${buyerEmail}` : '',
              `• Phone: ${phone}`,
              city ? `• Location: ${city}` : '',
              `• Solution: ${projectType}`,
              capacity ? `• Load / Bill / Size: ${capacity}` : '',
              roofInfo ? `• Roof: ${roofInfo}` : '',
              timeline ? `• Timeline: ${timeline}` : '',
              notes ? `• Notes: ${notes}` : '',
              utmTag,
            ].filter(Boolean).join('\n');
        const waUrl = `https://wa.me/${waNum}?text=${encodeURIComponent(waLines)}`;

        if (statusEl) {
          statusEl.setAttribute('aria-live', 'polite');
          const safeName = name.replace(/</g, '&lt;');
          if (relayOk) {
            statusEl.className = 'qf-status qf-ok';
            statusEl.innerHTML = bn
              ? `ধন্যবাদ, <strong>${safeName}</strong>! আপনার আনুষ্ঠানিক RFQ আমাদের ঢাকা ইঞ্জিনিয়ারিং ডেস্কে পৌঁছেছে।<br/><span class="v-rfq-ref">RFQ রেফারেন্স: ${rfqRef}</span><br/><div style="margin-top:8px;">দ্রুত BOQ পেতে বিদ্যুৎ বিল বা ছাদের ড্রয়িং হোয়াটসঅ্যাপে পাঠান: <a href="${waUrl}" target="_blank" rel="noopener" style="color:inherit;text-decoration:underline;font-weight:700;">হোয়াটসঅ্যাপ খুলুন (+880 1352-424213) →</a></div>`
              : `Thank you, <strong>${safeName}</strong>! Your formal RFQ has been delivered to our Dhaka engineering desk.<br/><span class="v-rfq-ref">RFQ Reference: ${rfqRef}</span><br/><div style="margin-top:8px;">To attach electricity bills or roof CAD for faster BOQ turnaround, continue on WhatsApp: <a href="${waUrl}" target="_blank" rel="noopener" style="color:inherit;text-decoration:underline;font-weight:700;">Open WhatsApp (+880 1352-424213) →</a></div>`;
            form.reset();
          } else {
            statusEl.className = 'qf-status qf-err';
            statusEl.innerHTML = bn
              ? `আপনার রেফারেন্স <strong>${rfqRef}</strong> তৈরি হয়েছে, তবে আপনার নেটওয়ার্ক থেকে ইমেইল রিলে নিশ্চিত হয়নি। তথ্য নিরাপদ রাখতে সরাসরি হোয়াটসঅ্যাপে পাঠান: <a href="${waUrl}" target="_blank" rel="noopener" style="color:inherit;text-decoration:underline;font-weight:700;">হোয়াটসঅ্যাপে RFQ পাঠান (+880 1352-424213) →</a>`
              : `We generated your reference <strong>${rfqRef}</strong>, but the email relay did not confirm delivery from your network. Please send your RFQ directly via WhatsApp so nothing is lost: <a href="${waUrl}" target="_blank" rel="noopener" style="color:inherit;text-decoration:underline;font-weight:700;">Send RFQ on WhatsApp (+880 1352-424213) →</a>`;
          }
        }
        if (submitBtn) {
          submitBtn.disabled = false;
          submitBtn.textContent = submitBtn.dataset.orig || (bn ? 'আনুষ্ঠানিক RFQ পাঠান →' : 'Submit Formal RFQ →');
        }
      });
    });
  }

  if (document.readyState === 'loading') {
    document.addEventListener('DOMContentLoaded', boot);
  } else {
    boot();
  }
})();
