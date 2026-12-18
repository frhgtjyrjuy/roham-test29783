# -*- coding: utf-8 -*-
"""
خزنده وب (Web Crawler)
صفحات را می‌خواند، متن و لینک‌ها را استخراج می‌کند و برای ایندکس آماده می‌کند.
"""
import re
import time
from urllib.parse import urlparse, urljoin, unquote
import requests
from bs4 import BeautifulSoup

HEADERS = {
    'User-Agent': 'JostojugarSearch/1.0 (+https://jostojugar.ir/bot; educational search engine)',
    'Accept': 'text/html,application/xhtml+xml',
    'Accept-Language': 'fa,en;q=0.8',
}

def is_allowed_by_robots(base_url, target_url):
    """بررسی ساده robots.txt — اگر خطا داد، اجازه بده."""
    try:
        parsed = urlparse(base_url)
        robots_url = f"{parsed.scheme}://{parsed.netloc}/robots.txt"
        r = requests.get(robots_url, headers=HEADERS, timeout=8)
        if r.status_code != 200:
            return True
        path = urlparse(target_url).path or '/'
        disallow = []
        current_agent = None
        for line in r.text.splitlines():
            line = line.strip()
            if line.lower().startswith('user-agent:'):
                current_agent = line.split(':', 1)[1].strip()
            elif line.lower().startswith('disallow:') and current_agent in ('*', 'JostojugarSearch'):
                p = line.split(':', 1)[1].strip()
                if p:
                    disallow.append(p)
        return not any(path.startswith(p) for p in disallow)
    except Exception:
        return True

def fetch_page(url):
    """یک صفحه را می‌خواند و (title, text, links, description) برمی‌گرداند."""
    try:
        r = requests.get(url, headers=HEADERS, timeout=12, allow_redirects=True)
        if r.status_code != 200 or 'text/html' not in r.headers.get('Content-Type', 'text/html'):
            return None
        soup = BeautifulSoup(r.text, 'html.parser')
        title = soup.title.get_text(strip=True) if soup.title else urlparse(url).netloc
        # حذف بخش‌های غیرمحتوایی
        for tag in soup(['script', 'style', 'noscript', 'nav', 'footer', 'header', 'aside', 'form', 'button', 'svg']):
            tag.decompose()
        meta = soup.find('meta', attrs={'name': 'description'})
        description = meta.get('content', '') if meta else ''
        # متن اصلی
        main = soup.find('main') or soup.find('article') or soup.body or soup
        text = main.get_text(separator=' ', strip=True)
        text = re.sub(r'\s+', ' ', text).strip()
        if len(text) < 100:
            text = soup.get_text(separator=' ', strip=True)
            text = re.sub(r'\s+', ' ', text).strip()
        # لینک‌ها
        links = []
        for a in soup.find_all('a', href=True):
            href = urljoin(url, a['href'])
            if href.startswith(('http://', 'https://')) and '#' not in href.split('?')[0]:
                links.append(href.split('#')[0])
        return {
            'title': title[:200] or url,
            'url': r.url,
            'content': text[:20000],
            'description': description[:500],
            'links': list(dict.fromkeys(links)),
        }
    except Exception as e:
        return {'error': str(e), 'url': url}

def crawl(start_url, max_depth=2, max_pages=20, log=None):
    """
    خزش BFS از start_url.
    log: تابع برای ثبت لاگ (اختیاری)
    برمی‌گرداند: لیست اسناد ایندکس‌شده + گزارش
    """
    def say(msg):
        if log:
            log(msg)

    if not start_url.startswith(('http://', 'https://')):
        start_url = 'https://' + start_url
    start_url = start_url.split('#')[0]
    base_netloc = urlparse(start_url).netloc

    queue = [(start_url, 0)]
    visited = set()
    docs = []
    errors = []

    say(f'شروع خزش از: {start_url}')

    while queue and len(visited) < max_pages:
        url, depth = queue.pop(0)
        if url in visited:
            continue
        visited.add(url)

        if not is_allowed_by_robots(start_url, url):
            say(f'⛔ robots.txt اجازه نمی‌دهد: {url}')
            continue

        say(f'📄 در حال خواندن ({len(visited)}/{max_pages}): {url}')
        page = fetch_page(url)
        if page is None:
            errors.append({'url': url, 'error': 'صفحه خوانده نشد یا HTML نیست'})
            continue
        if 'error' in page:
            errors.append({'url': url, 'error': page['error']})
            say(f'❌ خطا: {page["error"]}')
            continue

        docs.append({
            'title': page['title'],
            'url': page['url'],
            'content': page['content'],
            'lang': 'fa' if re.search(r'[\u0600-\u06FF]', page['content'][:500]) else 'en',
            'source': 'crawler',
        })
        say(f'✅ ایندکس شد: {page["title"][:60]}')

        if depth < max_depth:
            for link in page['links']:
                if urlparse(link).netloc == base_netloc and link not in visited:
                    queue.append((link, depth + 1))
        time.sleep(0.3)  # احترام به سرور

    say(f'تمام شد: {len(docs)} صفحه ایندکس شد، {len(errors)} خطا')
    return {'docs': docs, 'errors': errors, 'visited': len(visited)}
