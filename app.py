# -*- coding: utf-8 -*-
"""
جستجوگر - سرور اصلی (Flask)
API جستجو + خزنده + مدیریت ایندکس
اجرا: python3 app.py  →  http://0.0.0.0:5000
"""
import os
import threading
from flask import Flask, request, jsonify, send_from_directory, render_template

from search_engine import SearchIndex
from seed_data import SEED_DOCS
from crawler import crawl

BASE = os.path.dirname(os.path.abspath(__file__))
# در Railway می‌توان با متغیر DATA_DIR مسیر ذخیره ایندکس را عوض کرد (مثلاً یک Volume)
DATA_DIR = os.environ.get('DATA_DIR', os.path.join(BASE, 'data'))
INDEX_PATH = os.path.join(DATA_DIR, 'index.json')
os.makedirs(DATA_DIR, exist_ok=True)

app = Flask(__name__, template_folder=os.path.join(BASE, 'templates'),
            static_folder=os.path.join(BASE, 'static'))

# ---------- ساخت / بارگذاری ایندکس ----------
def build_index():
    if os.path.exists(INDEX_PATH):
        idx = SearchIndex.load(INDEX_PATH)
        if idx.docs:
            print(f'📂 ایندکس از فایل بارگذاری شد: {len(idx.docs)} سند')
            return idx
    idx = SearchIndex()
    for d in SEED_DOCS:
        idx.add_document(d['title'], d['url'], d['content'], d['lang'], 'seed')
    idx.save(INDEX_PATH)
    print(f'🌱 ایندکس اولیه ساخته شد: {len(idx.docs)} سند')
    return idx

index = build_index()
index_lock = threading.Lock()

# ---------- صفحات ----------
@app.route('/')
def home():
    return render_template('index.html')

# ---------- API ----------
@app.route('/api/search')
def api_search():
    q = request.args.get('q', '')
    page = int(request.args.get('page', 1))
    per_page = int(request.args.get('per_page', 10))
    lucky = request.args.get('lucky', '0') == '1'
    with index_lock:
        res = index.search(q, page=page, per_page=per_page)
    if lucky and res['results']:
        res['lucky_url'] = res['results'][0]['url']
    return jsonify(res)

@app.route('/api/suggest')
def api_suggest():
    q = request.args.get('q', '')
    with index_lock:
        return jsonify({'suggestions': index.suggest(q)})

@app.route('/api/stats')
def api_stats():
    with index_lock:
        s = index.stats()
        s['pages'] = [
            {'id': d['id'], 'title': d['title'], 'url': d['url'],
             'lang': d['lang'], 'source': d['source'],
             'words': len(d['content'].split())}
            for d in sorted(index.docs.values(), key=lambda x: x['id'], reverse=True)
        ]
    return jsonify(s)

@app.route('/api/crawl', methods=['POST'])
def api_crawl():
    data = request.get_json(force=True)
    url = data.get('url', '').strip()
    max_depth = min(int(data.get('depth', 1)), 3)
    max_pages = min(int(data.get('max_pages', 10)), 30)
    if not url:
        return jsonify({'error': 'آدرس وارد نشده است'}), 400

    logs = []
    result = crawl(url, max_depth=max_depth, max_pages=max_pages, log=logs.append)

    added = 0
    with index_lock:
        for d in result['docs']:
            # از ایندکس تکراری جلوگیری کن
            if any(x['url'] == d['url'] for x in index.docs.values()):
                continue
            index.add_document(d['title'], d['url'], d['content'], d['lang'], 'crawler')
            added += 1
        index.save(INDEX_PATH)

    return jsonify({
        'added': added, 'visited': result['visited'],
        'errors': result['errors'], 'logs': logs,
        'stats': index.stats(),
    })

@app.route('/api/add', methods=['POST'])
def api_add():
    data = request.get_json(force=True)
    title = data.get('title', '').strip()
    url = data.get('url', '').strip()
    content = data.get('content', '').strip()
    if not title or not content:
        return jsonify({'error': 'عنوان و متن لازم است'}), 400
    if not url:
        url = 'https://jostojugar.ir/page/' + str(hash(title) % 100000)
    with index_lock:
        doc_id = index.add_document(title, url, content, data.get('lang', 'fa'), 'manual')
        index.save(INDEX_PATH)
    return jsonify({'ok': True, 'id': doc_id})

@app.route('/api/pages/<int:doc_id>', methods=['DELETE'])
def api_delete(doc_id):
    with index_lock:
        ok = index.remove_document(doc_id)
        if ok:
            index.save(INDEX_PATH)
    return jsonify({'ok': ok})

@app.route('/api/reset', methods=['POST'])
def api_reset():
    global index
    with index_lock:
        index = SearchIndex()
        for d in SEED_DOCS:
            index.add_document(d['title'], d['url'], d['content'], d['lang'], 'seed')
        index.save(INDEX_PATH)
    return jsonify({'ok': True, 'stats': index.stats()})

if __name__ == '__main__':
    # در Railway پورت از متغیر محیطی PORT خوانده می‌شود (پورت پویا)
    PORT = int(os.environ.get('PORT', 5000))
    print(f'🚀 جستجوگر در حال اجرا: http://0.0.0.0:{PORT}')
    app.run(host='0.0.0.0', port=PORT, debug=False, threaded=True)
