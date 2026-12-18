// جستجوگر — منطق فرانت‌اند (دوزبانه فارسی/انگلیسی)
const $ = (s) => document.querySelector(s);
const $$ = (s) => document.querySelectorAll(s);

let lang = localStorage.getItem('jostojugar_lang') || 'fa';
let dark = localStorage.getItem('jostojugar_dark') === '1';
let currentQuery = '';
let currentPage = 1;
let currentTab = 'all';

const I18N = {
  fa: {
    dir: 'rtl', htmlLang: 'fa', toggleLabel: 'English',
    about: 'درباره', store: 'فروشگاه', signin: 'ورود', tagline: 'موتور جستجوی دوزبانه — فارسی و انگلیسی',
    search_ph: 'جستجو در وب...', search_btn: 'جستجوی جستجوگر', lucky_btn: 'شانسی هستم',
    tab_all: 'همه', tab_images: 'تصاویر', tab_news: 'اخبار', tab_videos: 'ویدیوها', tools: 'ابزارها',
    related: 'جستجوهای مرتبط', admin_title: '⚙️ مدیریت موتور جستجو و خزنده وب',
    crawler_title: 'خزنده وب (Crawler)', crawler_hint: 'آدرس یک سایت را بدهید تا صفحاتش خوانده و ایندکس شود. مثال: example.com یا fa.wikipedia.org/wiki/پایتون',
    crawl_url: 'آدرس سایت', depth: 'عمق خزش', max_pages: 'حداکثر صفحات', crawl_btn: 'شروع خزش و ایندکس', try: 'امتحان کنید:',
    add_title: 'افزودن صفحه دستی', f_title: 'عنوان', f_url: 'آدرس (اختیاری)', f_content: 'متن صفحه', add_btn: 'افزودن به ایندکس',
    pages_title: 'صفحات ایندکس‌شده', th_title: 'عنوان', th_url: 'آدرس', th_source: 'منبع', th_words: 'کلمات',
    reset_btn: 'بازنشانی ایندکس (دیتای نمونه)',
    country: 'ایران', f_about: 'درباره', f_ads: 'تبلیغات', f_biz: 'کسب‌وکار', f_privacy: 'حریم خصوصی', f_terms: 'شرایط', f_settings: 'تنظیمات',
    results_for: (n, t) => `حدود ${n} نتیجه یافت شد (${t} ثانیه)`,
    no_results: 'نتیجه‌ای یافت نشد', no_results_hint: 'املا را بررسی کنید یا کلمات کلیدی دیگری امتحان کنید.',
    did_you_mean: 'آیا منظورتان این بود؟', crawling: 'در حال خزش...', crawl_done: (a, v) => `✅ خزش تمام شد: ${a} صفحه جدید ایندکس شد (بازدید: ${v})`,
    added_ok: '✅ صفحه به ایندکس اضافه شد', deleted_ok: '🗑️ صفحه حذف شد', reset_ok: '🔄 ایندکس بازنشانی شد',
    st_docs: 'سند ایندکس‌شده', st_vocab: 'واژه در واژگان', st_words: 'کلمه در ایندکس', st_avg: 'میانگین طول سند',
    src_seed: 'نمونه', src_crawler: 'خزنده', src_manual: 'دستی',
    home_lang_line: 'جستجوگر به زبان‌های فارسی و انگلیسی ارائه می‌شود',
    images_soon: 'جستجوی تصاویر در نسخه بعدی اضافه می‌شود — فعلاً نتایج وب را ببینید.',
    news_soon: 'جستجوی اخبار در نسخه بعدی اضافه می‌شود — فعلاً نتایج وب را ببینید.',
    videos_soon: 'جستجوی ویدیو در نسخه بعدی اضافه می‌شود — فعلاً نتایج وب را ببینید.',
    voice_soon: 'جستجوی صوتی به‌زودی اضافه می‌شود 🎤',
    error: 'خطا در ارتباط با سرور',
  },
  en: {
    dir: 'ltr', htmlLang: 'en', toggleLabel: 'فارسی',
    about: 'About', store: 'Store', signin: 'Sign in', tagline: 'Bilingual Search Engine — Persian & English',
    search_ph: 'Search the web...', search_btn: 'Jostojugar Search', lucky_btn: "I'm Feeling Lucky",
    tab_all: 'All', tab_images: 'Images', tab_news: 'News', tab_videos: 'Videos', tools: 'Tools',
    related: 'Related searches', admin_title: '⚙️ Search Engine Admin & Web Crawler',
    crawler_title: 'Web Crawler', crawler_hint: 'Give a website URL and its pages will be fetched and indexed. Example: example.com or en.wikipedia.org/wiki/Python',
    crawl_url: 'Website URL', depth: 'Crawl depth', max_pages: 'Max pages', crawl_btn: 'Start Crawling & Indexing', try: 'Try:',
    add_title: 'Add Page Manually', f_title: 'Title', f_url: 'URL (optional)', f_content: 'Page content', add_btn: 'Add to Index',
    pages_title: 'Indexed Pages', th_title: 'Title', th_url: 'URL', th_source: 'Source', th_words: 'Words',
    reset_btn: 'Reset Index (seed data)',
    country: 'Iran', f_about: 'About', f_ads: 'Advertising', f_biz: 'Business', f_privacy: 'Privacy', f_terms: 'Terms', f_settings: 'Settings',
    results_for: (n, t) => `About ${n} results (${t} seconds)`,
    no_results: 'No results found', no_results_hint: 'Check your spelling or try different keywords.',
    did_you_mean: 'Did you mean:', crawling: 'Crawling...', crawl_done: (a, v) => `✅ Done: ${a} new pages indexed (visited: ${v})`,
    added_ok: '✅ Page added to index', deleted_ok: '🗑️ Page deleted', reset_ok: '🔄 Index reset',
    st_docs: 'Indexed documents', st_vocab: 'Vocabulary terms', st_words: 'Words in index', st_avg: 'Avg. doc length',
    src_seed: 'Seed', src_crawler: 'Crawler', src_manual: 'Manual',
    home_lang_line: 'Jostojugar is offered in Persian and English',
    images_soon: 'Image search is coming in the next version — see web results for now.',
    news_soon: 'News search is coming in the next version — see web results for now.',
    videos_soon: 'Video search is coming in the next version — see web results for now.',
    voice_soon: 'Voice search is coming soon 🎤',
    error: 'Server connection error',
  },
};
const t = () => I18N[lang];

function applyLang() {
  const d = t();
  document.documentElement.lang = d.htmlLang;
  document.documentElement.dir = d.dir;
  document.title = lang === 'fa' ? 'جستجوگر — Jostojugar Search' : 'Jostojugar Search';
  $('#langToggle').textContent = d.toggleLabel;
  $$('[data-i18n]').forEach(el => { const k = el.dataset.i18n; if (d[k]) el.textContent = d[k]; });
  $$('[data-i18n-ph]').forEach(el => { const k = el.dataset.i18nPh; if (d[k]) el.placeholder = d[k]; });
  $('#homeLangLine').textContent = d.home_lang_line;
  localStorage.setItem('jostojugar_lang', lang);
}

function applyTheme() {
  document.body.classList.toggle('dark', dark);
  $('#themeToggle').textContent = dark ? '☀️' : '🌙';
  localStorage.setItem('jostojugar_dark', dark ? '1' : '0');
}

function toast(msg) {
  const el = $('#toast');
  el.textContent = msg;
  el.classList.add('show');
  setTimeout(() => el.classList.remove('show'), 3200);
}

function showView(view) {
  $('#homeView').style.display = view === 'home' ? 'flex' : 'none';
  $('#resultsView').style.display = view === 'results' ? 'block' : 'none';
  $('#adminPanel').style.display = view === 'admin' ? 'block' : 'none';
  window.scrollTo(0, 0);
}

// ---------- جستجو ----------
async function doSearch(q, page = 1, lucky = false) {
  q = (q || '').trim();
  if (!q) return;
  currentQuery = q;
  currentPage = page;
  showView('results');
  $('#resultsInput').value = q;
  $('#resultsList').innerHTML = '<p class="result-stats">⏳ ...</p>';
  $('#pagination').innerHTML = '';
  $('#didYouMean').style.display = 'none';

  try {
    const url = `/api/search?q=${encodeURIComponent(q)}&page=${page}&per_page=10${lucky ? '&lucky=1' : ''}`;
    const res = await fetch(url);
    const data = await res.json();

    if (lucky && data.lucky_url) { window.location.href = data.lucky_url; return; }

    if (currentTab !== 'all') {
      const msg = currentTab === 'images' ? t().images_soon : currentTab === 'news' ? t().news_soon : t().videos_soon;
      $('#resultStats').textContent = msg;
      $('#resultsList').innerHTML = '';
      return;
    }

    $('#resultStats').textContent = t().results_for(data.total.toLocaleString(), data.time);

    if (data.suggestion) {
      const box = $('#didYouMean');
      box.style.display = 'block';
      box.innerHTML = `${t().did_you_mean} <a href="#" id="dymLink">${escapeHtml(data.suggestion)}</a>`;
      $('#dymLink').onclick = (e) => { e.preventDefault(); doSearch(data.suggestion); };
    }

    if (!data.results.length) {
      $('#resultsList').innerHTML = `<div class="empty-state"><div class="big">🔍</div><h2>${t().no_results}</h2><p>${t().no_results_hint}</p></div>`;
      $('#relatedBox').style.display = 'none';
      return;
    }

    $('#resultsList').innerHTML = data.results.map(r => `
      <div class="result-item">
        <div class="result-url"><span class="favicon">${faviconLetter(r.url)}</span><span>${escapeHtml(r.url)}</span></div>
        <div class="result-title"><a href="${escapeHtml(r.url)}" target="_blank" rel="noopener">${r.title}</a></div>
        <div class="result-snippet">${r.snippet}</div>
        <div class="result-meta">${r.source === 'crawler' ? '🕷️ ' + t().src_crawler : r.source === 'manual' ? '✍️ ' + t().src_manual : '🌱 ' + t().src_seed} · ${r.lang === 'fa' ? 'فارسی' : 'English'}</div>
      </div>`).join('');

    // صفحه‌بندی
    let pg = '';
    for (let i = 1; i <= data.pages; i++) {
      pg += `<button class="${i === page ? 'active' : ''}" data-page="${i}">${i}</button>`;
    }
    $('#pagination').innerHTML = pg;
    $$('#pagination button').forEach(b => b.onclick = () => doSearch(currentQuery, +b.dataset.page));

    // جستجوهای مرتبط
    const words = currentQuery.split(/\s+/).filter(w => w.length > 2);
    if (words.length) {
      const rel = words.map(w => `${w} چیست`).concat(words.map(w => `${w} آموزش`)).slice(0, 5);
      $('#relatedList').innerHTML = rel.map(r => `<button data-q="${escapeHtml(r)}">🔍 ${escapeHtml(r)}</button>`).join('');
      $$('#relatedList button').forEach(b => b.onclick = () => doSearch(b.dataset.q));
      $('#relatedBox').style.display = 'block';
    }
  } catch (e) {
    $('#resultsList').innerHTML = `<p>${t().error}</p>`;
  }
}

function faviconLetter(url) {
  try { return new URL(url).hostname[0].toUpperCase(); } catch { return '🌐'; }
}
function escapeHtml(s) {
  return String(s).replace(/[&<>"']/g, c => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;', "'": '&#39;' }[c]));
}

// ---------- پیشنهاد خودکار ----------
function setupSuggest(inputEl, boxEl) {
  let timer;
  inputEl.addEventListener('input', () => {
    clearTimeout(timer);
    const q = inputEl.value.trim();
    $('#clearBtn').style.display = q ? 'block' : 'none';
    if (q.length < 2) { boxEl.classList.remove('show'); return; }
    timer = setTimeout(async () => {
      try {
        const res = await fetch(`/api/suggest?q=${encodeURIComponent(q)}`);
        const data = await res.json();
        if (!data.suggestions.length) { boxEl.classList.remove('show'); return; }
        boxEl.innerHTML = data.suggestions.map(s =>
          `<button type="button" data-s="${escapeHtml(s)}"><span class="sg-icon">🔍</span><span>${escapeHtml(s)}</span></button>`).join('');
        boxEl.classList.add('show');
        boxEl.querySelectorAll('button').forEach(b => b.onclick = () => {
          boxEl.classList.remove('show');
          doSearch(b.dataset.s);
        });
      } catch {}
    }, 180);
  });
  inputEl.addEventListener('keydown', (e) => {
    if (e.key === 'Escape') boxEl.classList.remove('show');
  });
  document.addEventListener('click', (e) => {
    if (!boxEl.contains(e.target) && e.target !== inputEl) boxEl.classList.remove('show');
  });
}

// ---------- مدیریت ----------
async function loadStats() {
  try {
    const res = await fetch('/api/stats');
    const s = await res.json();
    $('#statsGrid').innerHTML = `
      <div class="stat-card"><div class="num">${s.documents}</div><div class="lbl">${t().st_docs}</div></div>
      <div class="stat-card"><div class="num">${s.vocabulary}</div><div class="lbl">${t().st_vocab}</div></div>
      <div class="stat-card"><div class="num">${s.total_words.toLocaleString()}</div><div class="lbl">${t().st_words}</div></div>
      <div class="stat-card"><div class="num">${s.avg_doc_length}</div><div class="lbl">${t().st_avg}</div></div>`;
    $('#pagesBody').innerHTML = s.pages.map(p => `
      <tr>
        <td>${p.id}</td>
        <td>${escapeHtml(p.title)}</td>
        <td class="url-cell"><a href="${escapeHtml(p.url)}" target="_blank" rel="noopener">${escapeHtml(p.url)}</a></td>
        <td><span class="src-badge">${p.source === 'crawler' ? '🕷️ ' + t().src_crawler : p.source === 'manual' ? '✍️ ' + t().src_manual : '🌱 ' + t().src_seed}</span></td>
        <td>${p.words}</td>
        <td><button class="del-btn" data-id="${p.id}" title="حذف">🗑️</button></td>
      </tr>`).join('');
    $$('#pagesBody .del-btn').forEach(b => b.onclick = async () => {
      await fetch(`/api/pages/${b.dataset.id}`, { method: 'DELETE' });
      toast(t().deleted_ok);
      loadStats();
    });
  } catch {}
}

function openAdmin() { showView('admin'); loadStats(); }

// ---------- رویدادها ----------
$('#homeForm').addEventListener('submit', (e) => { e.preventDefault(); doSearch($('#homeInput').value); });
$('#resultsForm').addEventListener('submit', (e) => { e.preventDefault(); doSearch($('#resultsInput').value); });
$('#searchBtn').onclick = () => doSearch($('#homeInput').value);
$('#luckyBtn').onclick = () => doSearch($('#homeInput').value, 1, true);
$('#homeSearchIcon').onclick = () => doSearch($('#homeInput').value);
$('#clearBtn').onclick = () => { $('#homeInput').value = ''; $('#clearBtn').style.display = 'none'; $('#homeInput').focus(); };
$('#resultsClear').onclick = () => { $('#resultsInput').value = ''; $('#resultsInput').focus(); };
$('#micBtn').onclick = () => toast(t().voice_soon);
$('#miniLogo').onclick = (e) => { e.preventDefault(); showView('home'); };
$('#menuBtn').onclick = () => toast('Jostojugar v1.0 — Search Engine');
$('#langToggle').onclick = () => { lang = lang === 'fa' ? 'en' : 'fa'; applyLang(); };
$('#themeToggle').onclick = () => { dark = !dark; applyTheme(); };
$('#adminBtn').onclick = openAdmin;
$('#adminBtn2').onclick = openAdmin;
$('#closeAdmin').onclick = () => showView(currentQuery ? 'results' : 'home');
$$('.tab[data-tab]').forEach(tab => tab.onclick = () => {
  $$('.tab[data-tab]').forEach(x => x.classList.remove('active'));
  tab.classList.add('active');
  currentTab = tab.dataset.tab;
  if (currentQuery) doSearch(currentQuery, 1);
});
$('#toolsBtn').onclick = openAdmin;

$$('.chip').forEach(c => c.onclick = () => { $('#crawlUrl').value = c.dataset.url; });

$('#crawlBtn').onclick = async () => {
  const url = $('#crawlUrl').value.trim();
  if (!url) return;
  const btn = $('#crawlBtn');
  btn.disabled = true;
  btn.textContent = t().crawling;
  const log = $('#crawlLog');
  log.style.display = 'block';
  log.textContent = '⏳ ...\n';
  try {
    const res = await fetch('/api/crawl', {
      method: 'POST', headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify({ url, depth: +$('#crawlDepth').value, max_pages: +$('#crawlMax').value }),
    });
    const data = await res.json();
    log.textContent = (data.logs || []).join('\n') + '\n' + t().crawl_done(data.added, data.visited);
    toast(t().crawl_done(data.added, data.visited));
    loadStats();
  } catch { log.textContent += '\n' + t().error; }
  btn.disabled = false;
  btn.textContent = t().crawl_btn;
};

$('#addBtn').onclick = async () => {
  const body = { title: $('#addTitle').value.trim(), url: $('#addUrl').value.trim(), content: $('#addContent').value.trim(), lang };
  if (!body.title || !body.content) { toast(lang === 'fa' ? 'عنوان و متن را وارد کنید' : 'Title and content required'); return; }
  await fetch('/api/add', { method: 'POST', headers: { 'Content-Type': 'application/json' }, body: JSON.stringify(body) });
  toast(t().added_ok);
  $('#addTitle').value = ''; $('#addUrl').value = ''; $('#addContent').value = '';
  loadStats();
};

$('#resetBtn').onclick = async () => {
  await fetch('/api/reset', { method: 'POST' });
  toast(t().reset_ok);
  loadStats();
};

// ---------- شروع ----------
setupSuggest($('#homeInput'), $('#homeSuggest'));
setupSuggest($('#resultsInput'), $('#resultsSuggest'));
applyLang();
applyTheme();
