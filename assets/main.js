(() => {
  const hd = document.querySelector('.hd');
  const onScroll = () => hd && hd.classList.toggle('is-scrolled', scrollY > 30);
  addEventListener('scroll', onScroll, { passive: true }); onScroll();

  const mb = document.querySelector('.menu-btn');
  if (mb) mb.addEventListener('click', () => document.body.classList.toggle('menu-open'));
  document.querySelectorAll('.gnav a').forEach(a => a.addEventListener('click', () => document.body.classList.remove('menu-open')));

  // 数字のカウントアップ
  const count = el => {
    const to = parseFloat(el.dataset.to), dec = (el.dataset.to.split('.')[1] || '').length;
    const t0 = performance.now(), dur = 1800;
    const fmt = v => v.toLocaleString('ja-JP', { minimumFractionDigits: dec, maximumFractionDigits: dec });
    const tick = now => {
      const p = Math.min(1, (now - t0) / dur), e = 1 - Math.pow(1 - p, 4);
      el.textContent = fmt(to * e);
      if (p < 1) requestAnimationFrame(tick);
    };
    requestAnimationFrame(tick);
  };

  const io = new IntersectionObserver(es => es.forEach(e => {
    if (!e.isIntersecting) return;
    e.target.classList.add('is-in');
    e.target.querySelectorAll('[data-to]').forEach(count);
    if (e.target.matches('[data-to]')) count(e.target);
    io.unobserve(e.target);
  }), { threshold: .18, rootMargin: '0px 0px -6% 0px' });
  document.querySelectorAll('.rv,.mask,.flow,.nums,.kpis,.ph,[data-to]').forEach(el => io.observe(el));

  // 横動画のループ：画面に入った時だけ再生する（再生できない時は表紙の画像のまま）
  if (!matchMedia('(prefers-reduced-motion:reduce)').matches) {
    const vo = new IntersectionObserver(es => es.forEach(e => {
      if (e.isIntersecting) { e.target.muted = true; e.target.play().catch(() => {}); } else e.target.pause();
    }), { rootMargin: '0px 200px' });
    document.querySelectorAll('video[data-loop]').forEach(v => vo.observe(v));
  }

  // お問い合わせフォーム
  const form = document.querySelector('#contact-form');
  if (form) form.addEventListener('submit', async ev => {
    ev.preventDefault();
    const btn = form.querySelector('button[type=submit]');
    const endpoint = form.dataset.endpoint;
    const data = new FormData(form);
    data.set('services', data.getAll('service').join('、'));
    btn.disabled = true; btn.querySelector('.lbl').textContent = '送信中…';
    try {
      if (!endpoint) throw new Error('no endpoint');
      await fetch(endpoint, { method: 'POST', mode: 'no-cors', body: new URLSearchParams(data) });
      form.querySelector('.fields').style.display = 'none';
      form.querySelector('.form-msg').style.display = 'block';
      form.scrollIntoView({ behavior: 'smooth', block: 'center' });
    } catch (e) {
      alert('送信できませんでした。時間をおいて、もう一度お試しください。');
      btn.disabled = false; btn.querySelector('.lbl').textContent = '送信する';
    }
  });
})();
// 確認用：?shot を付けると全部の動きを最初から表示する
if (location.search.includes('shot')) { const st=document.createElement('style'); st.textContent='*,*::before,*::after{transition:none!important;animation-duration:0s!important;animation-delay:0s!important}'; document.head.appendChild(st); }
if (location.search.includes('shot')) document.querySelectorAll('.rv,.mask,.flow,.ph').forEach(e => { e.classList.add('is-in'); e.querySelectorAll('[data-to]').forEach(n => n.textContent = Number(n.dataset.to).toLocaleString('ja-JP')); });
