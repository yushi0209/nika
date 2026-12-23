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

  // トップのスマホ動画：再生が始まったら画像から切り替える（再生できない時は画像のまま）
  const yts = [...document.querySelectorAll('iframe[data-yt]')];
  if (yts.length) {
    addEventListener('message', e => {
      if (!/youtube(-nocookie)?\.com$/.test(new URL(e.origin).hostname)) return;
      const f = yts.find(x => x.contentWindow === e.source);
      if (!f || typeof e.data !== 'string') return;
      let d; try { d = JSON.parse(e.data); } catch { return; }
      const st = d.event === 'onStateChange' ? d.info : d.info && d.info.playerState;
      if (st === 1) [0, 800, 2500].forEach(t => setTimeout(() => ['captions', 'cc'].forEach(m => // 自動字幕を消す
        f.contentWindow.postMessage(JSON.stringify({ event: 'command', func: 'unloadModule', args: [m] }), '*')), t));
      if (st === 1 && !f._t && !f.classList.contains('is-on')) {
        f.style.width = '542px'; setTimeout(() => { f.style.width = ''; }, 300); // 枠の大きさを読み直させて、動画のずれを防ぐ
        f._t = setTimeout(() => { f.classList.add('is-on'); f._t = 0; }, 3600); // YouTubeのロゴ表示が消えてから見せる
      }
      if (st === 0) { clearTimeout(f._t); f._t = 0; f.classList.remove('is-on'); }
    });
    const start = () => yts.forEach(f => {
      const id = f.dataset.yt;
      f.addEventListener('load', () => f.contentWindow.postMessage(JSON.stringify({ event: 'listening', id }), '*'));
      f.src = `https://www.youtube-nocookie.com/embed/${id}?autoplay=1&mute=1&controls=0&loop=1&playlist=${id}&playsinline=1&rel=0&disablekb=1&iv_load_policy=3&enablejsapi=1&origin=${encodeURIComponent(location.origin)}`;
    });
    if (!matchMedia('(prefers-reduced-motion:reduce)').matches) start();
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
