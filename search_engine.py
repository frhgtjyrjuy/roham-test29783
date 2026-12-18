# -*- coding: utf-8 -*-
"""
موتور جستجو - بخش ایندکس و رتبه‌بندی (BM25)
Search Engine Core: Inverted Index + BM25 Ranking + Persian NLP
"""
import re
import math
import json
import os
from collections import defaultdict, Counter

# ---------- نرمال‌سازی فارسی ----------
FA_CHAR_MAP = {
    'ي': 'ی', 'ى': 'ی', 'ك': 'ک', 'ة': 'ه', 'ؤ': 'و', 'إ': 'ا',
    'أ': 'ا', 'ٱ': 'ا', '‌': ' ', '‍': '', '‏': '', '‎': '',
}
FA_DIACRITICS = re.compile(r'[\u064B-\u0652\u0670]')  # اعراب

FA_STOPWORDS = {
    'در', 'از', 'به', 'با', 'و', 'یا', 'که', 'این', 'آن', 'را', 'برای',
    'بر', 'تا', 'هم', 'نیز', 'می', 'نمی', 'است', 'بود', 'شد', 'کرده',
    'می‌شود', 'می‌کند', 'کرد', 'شده', 'کنند', 'کند', 'شود', 'هست',
    'هستند', 'بوده', 'اگر', 'اما', 'چون', 'پس', 'ولی', 'چرا', 'چگونه',
    'کجا', 'کی', 'چه', 'چی', 'هر', 'همه', 'خود', 'خودش', 'خودشان',
    'من', 'تو', 'او', 'ما', 'شما', 'آن‌ها', 'آنها', 'ایشان', 'اینکه',
    'همان', 'همین', 'چنین', 'چنان', 'آنچه', 'آن‌چه', 'بدون', 'داخل',
    'روی', 'زیر', 'بین', 'بعد', 'قبل', 'نزد', 'علیه', 'حول', 'مقابل',
    'ضمن', 'لذا', 'بنابراین', 'همچنین', 'علاوه', 'البته', 'شاید',
    'تقریباً', 'حدود', 'فقط', 'تنها', 'حتی', 'باز', 'دیگر', 'جدید',
    'اول', 'دوم', 'سوم', 'یک', 'دو', 'سه', 'چهار', 'پنج', 'شش', 'هفت',
    'هشت', 'نه', 'ده', 'صد', 'هزار', 'میلیون', 'بسیار', 'خیلی',
    'کم', 'زیاد', 'بیشتر', 'کمتر', 'بهترین', 'بدترین', 'خوب', 'بد',
    'بزرگ', 'کوچک', 'بلند', 'کوتاه', 'تازه', 'قدیمی', 'امروز', 'دیروز',
    'فردا', 'اکنون', 'حالا', 'بعداً', 'قبلاً', 'همیشه', 'هیچ‌وقت',
    'گاهی', 'اغلب', 'معمولاً', 'حتماً', 'قطعاً', 'واقعاً', 'جداً',
    'لطفاً', 'خواهش', 'بله', 'خیر', 'نه', 'آری', 'چونکه', 'اگرچه',
    'هرچند', 'درحالی‌که', 'درحالیکه', 'به‌طوری‌که', 'به‌طوریکه',
    'همان‌طور', 'همانطور', 'به‌همین‌ترتیب', 'به‌همین‌ترتیب',
    'ازاین‌رو', 'ازاینرو', 'به‌علاوه', 'به‌عبارت‌دیگر', 'به‌عبارت‌دیگر',
    'یعنی', 'مثلاً', 'مثل', 'مانند', 'نظیر', 'ازجمله', 'از جمله',
    'شامل', 'حاوی', 'دارای', 'مربوط', 'مربوطه', 'مربوط‌به', 'مربوط‌به',
    'درباره', 'درمورد', 'در مورد', 'نسبت', 'نسبت‌به', 'نسبت‌به',
    'مطابق', 'برابر', 'مساوی', 'متفاوت', 'مختلف', 'مشابه', 'همانند',
    'می‌باشد', 'می‌باشند', 'می‌بود', 'می‌بودند', 'می‌شود', 'می‌شوند',
    'می‌کند', 'می‌کنند', 'می‌کرد', 'می‌کردند', 'می‌خواهد', 'می‌خواهند',
    'می‌خواست', 'می‌خواستند', 'می‌تواند', 'می‌توانند', 'می‌توانست',
    'می‌توانستند', 'می‌باید', 'می‌بایست', 'می‌فرماید', 'می‌فرمایند',
    'می‌فرمود', 'می‌فرمودند', 'می‌رود', 'می‌روند', 'می‌رفت', 'می‌رفتند',
    'می‌آید', 'می‌آیند', 'می‌آمد', 'می‌آمدند', 'می‌داند', 'می‌دانند',
    'می‌دانست', 'می‌دانستند', 'می‌بیند', 'می‌بینند', 'می‌دید', 'می‌دیدند',
    'می‌گوید', 'می‌گویند', 'می‌گفت', 'می‌گفتند', 'می‌شنود', 'می‌شنوند',
    'می‌شنید', 'می‌شنیدند', 'می‌فهمد', 'می‌فهمند', 'می‌فهمید', 'می‌فهمیدند',
    'می‌داند', 'می‌دانند', 'می‌داند', 'می‌دانند',
    'ام', 'ات', 'اش', 'مان', 'تان', 'شان', 'یم', 'ید', 'ند', 'م',
    'ت', 'ش', 'ن', 'ی', 'ه', 'ا', 'و', 'ب', 'پ', 'چ', 'ج', 'خ', 'د',
    'ذ', 'ر', 'ز', 'ژ', 'س', 'ش', 'ص', 'ض', 'ط', 'ظ', 'ع', 'غ', 'ف',
    'ق', 'ک', 'گ', 'ل', 'م', 'ن', 'ه', 'و', 'ی',
    'های', 'ها', 'تر', 'ترین', 'ام', 'ات', 'اش', 'مان', 'تان', 'شان',
    'یم', 'ید', 'ند', 'م', 'ت', 'ش', 'ن', 'ی', 'ه', 'ا', 'و', 'ب',
    'پ', 'چ', 'ج', 'خ', 'د', 'ذ', 'ر', 'ز', 'ژ', 'س', 'ش', 'ص', 'ض',
    'ط', 'ظ', 'ع', 'غ', 'ف', 'ق', 'ک', 'گ', 'ل', 'م', 'ن', 'ه', 'و', 'ی',
}

EN_STOPWORDS = {
    'the', 'a', 'an', 'and', 'or', 'of', 'to', 'in', 'is', 'are', 'was',
    'were', 'be', 'been', 'being', 'have', 'has', 'had', 'do', 'does',
    'did', 'will', 'would', 'could', 'should', 'may', 'might', 'must',
    'shall', 'can', 'it', 'its', 'this', 'that', 'these', 'those', 'i',
    'you', 'he', 'she', 'we', 'they', 'them', 'his', 'her', 'their',
    'our', 'your', 'my', 'me', 'him', 'us', 'what', 'which', 'who',
    'whom', 'when', 'where', 'why', 'how', 'all', 'any', 'both', 'each',
    'few', 'more', 'most', 'other', 'some', 'such', 'no', 'nor', 'not',
    'only', 'own', 'same', 'so', 'than', 'too', 'very', 'just', 'also',
    'as', 'at', 'by', 'for', 'from', 'on', 'with', 'about', 'into',
    'through', 'after', 'before', 'between', 'under', 'over', 'again',
    'further', 'once', 'here', 'there', 'if', 'but', 'because', 'until',
    'while', 'per', 'via', 'etc', 'one', 'two', 'first', 'new', 'many',
    'much', 'well', 'way', 'even', 'back', 'still', 'already', 'yet',
}

# ---------- توابع نرمال‌سازی و توکنایز ----------
def normalize(text: str) -> str:
    if not text:
        return ''
    text = FA_DIACRITICS.sub('', text)
    for k, v in FA_CHAR_MAP.items():
        text = text.replace(k, v)
    text = text.lower()
    # نیم‌فاصله را به فاصله تبدیل کن (برای توکنایز بهتر)
    text = text.replace('\u200c', ' ')
    return text

def tokenize(text: str, remove_stopwords=True):
    text = normalize(text)
    # نگه‌داشتن حروف فارسی/انگلیسی/عدد
    tokens = re.findall(r'[\u0600-\u06FFa-zA-Z0-9]+', text)
    result = []
    for t in tokens:
        if len(t) < 2:
            continue
        if remove_stopwords and (t in FA_STOPWORDS or t in EN_STOPWORDS):
            continue
        result.append(stem(t))
    return result

def stem(word: str) -> str:
    """ریشه‌یابی سبک فارسی/انگلیسی"""
    # فارسی: حذف پسوندهای جمع و صفت
    fa_suffixes = ['های', 'ها', 'تر', 'ترین', 'ام', 'ات', 'اش', 'مان', 'تان', 'شان', 'یم', 'ید', 'ند']
    # فقط اگر کلمه فارسی باشد
    if re.search(r'[\u0600-\u06FF]', word):
        for suf in sorted(fa_suffixes, key=len, reverse=True):
            if word.endswith(suf) and len(word) - len(suf) >= 3:
                word = word[:-len(suf)]
                break
        # حذف پیشوند می/نمی
        if word.startswith('می') and len(word) > 4:
            word = word[2:]
        if word.startswith('نمی') and len(word) > 5:
            word = word[3:]
    else:
        # انگلیسی: حذف ing/ed/es/s
        if len(word) > 5 and word.endswith('ing'):
            word = word[:-3]
        elif len(word) > 4 and word.endswith('ed'):
            word = word[:-2]
        elif len(word) > 4 and word.endswith('es'):
            word = word[:-2]
        elif len(word) > 3 and word.endswith('s') and not word.endswith('ss'):
            word = word[:-1]
    return word

def levenshtein(a: str, b: str) -> int:
    if a == b:
        return 0
    la, lb = len(a), len(b)
    if la == 0:
        return lb
    if lb == 0:
        return la
    prev = list(range(lb + 1))
    for i, ca in enumerate(a, 1):
        cur = [i]
        for j, cb in enumerate(b, 1):
            cur.append(min(prev[j] + 1, cur[j-1] + 1, prev[j-1] + (ca != cb)))
        prev = cur
    return prev[lb]

# ---------- ایندکس معکوس + BM25 ----------
class SearchIndex:
    def __init__(self):
        self.docs = {}  # id -> {title, url, content, lang, source}
        self.inverted = defaultdict(dict)  # term -> {doc_id: tf}
        self.doc_len = {}  # doc_id -> length
        self.total_len = 0
        self.vocab = set()
        self.next_id = 1

    def add_document(self, title, url, content, lang='fa', source='seed'):
        doc_id = self.next_id
        self.next_id += 1
        full_text = f"{title} {title} {content}"  # عنوان وزن بیشتری دارد
        tokens = tokenize(full_text)
        tf = Counter(tokens)
        self.docs[doc_id] = {
            'id': doc_id, 'title': title, 'url': url,
            'content': content, 'lang': lang, 'source': source,
        }
        self.doc_len[doc_id] = len(tokens)
        self.total_len += len(tokens)
        for term, count in tf.items():
            self.inverted[term][doc_id] = count
            self.vocab.add(term)
        return doc_id

    def remove_document(self, doc_id):
        if doc_id not in self.docs:
            return False
        tokens = tokenize(f"{self.docs[doc_id]['title']} {self.docs[doc_id]['title']} {self.docs[doc_id]['content']}")
        for term in set(tokens):
            if term in self.inverted and doc_id in self.inverted[term]:
                del self.inverted[term][doc_id]
                if not self.inverted[term]:
                    del self.inverted[term]
                    self.vocab.discard(term)
        self.total_len -= self.doc_len.get(doc_id, 0)
        del self.doc_len[doc_id]
        del self.docs[doc_id]
        return True

    def avg_len(self):
        return self.total_len / len(self.docs) if self.docs else 0

    def bm25(self, query_terms, doc_id):
        N = len(self.docs)
        if N == 0:
            return 0.0
        avgdl = self.avg_len() or 1
        dl = self.doc_len.get(doc_id, 0)
        k1, b = 1.5, 0.75
        score = 0.0
        for term in query_terms:
            postings = self.inverted.get(term)
            if not postings or doc_id not in postings:
                continue
            tf = postings[doc_id]
            df = len(postings)
            idf = math.log(1 + (N - df + 0.5) / (df + 0.5))
            denom = tf + k1 * (1 - b + b * dl / avgdl)
            score += idf * (tf * (k1 + 1)) / denom
        return score

    def search(self, query, page=1, per_page=10):
        import time
        start = time.time()
        query = (query or '').strip()
        if not query:
            return {'results': [], 'total': 0, 'time': 0, 'suggestion': None, 'query': query}

        # اپراتورها: site:xxx  -term  "عبارت دقیق"
        site_filter = None
        exclude_terms = []
        phrase = None

        m = re.search(r'site:(\S+)', query)
        if m:
            site_filter = m.group(1).lower()
            query = query.replace(m.group(0), '').strip()

        for m in re.finditer(r'-(\S+)', query):
            exclude_terms.extend(tokenize(m.group(1)))
        query = re.sub(r'-\S+', '', query).strip()

        m = re.search(r'"([^"]+)"', query)
        if m:
            phrase = normalize(m.group(1))
            query = query.replace(m.group(0), '').strip()

        query_terms = tokenize(query)
        if phrase:
            query_terms.extend(tokenize(phrase))

        # کاندیدها از ایندکس معکوس
        candidates = set()
        for term in query_terms:
            if term in self.inverted:
                candidates.update(self.inverted[term].keys())

        # اگر هیچ کلمه‌ای در ایندکس نبود، پیشنهاد اصلاح بده
        suggestion = None
        if not candidates and query_terms:
            suggestion = self.did_you_mean(query_terms)

        scored = []
        for doc_id in candidates:
            doc = self.docs[doc_id]
            if site_filter and site_filter not in doc['url'].lower():
                continue
            if any(doc_id in self.inverted.get(t, {}) for t in exclude_terms):
                continue
            if phrase:
                hay = normalize(doc['title'] + ' ' + doc['content'])
                if phrase not in hay:
                    continue
            score = self.bm25(query_terms, doc_id)
            # بوست عنوان
            title_tokens = set(tokenize(doc['title']))
            title_hits = sum(1 for t in query_terms if t in title_tokens)
            score += title_hits * 2.0
            if score > 0:
                scored.append((score, doc_id))

        scored.sort(reverse=True)
        total = len(scored)
        start_idx = (page - 1) * per_page
        page_items = scored[start_idx:start_idx + per_page]

        results = []
        for score, doc_id in page_items:
            doc = self.docs[doc_id]
            snippet = self.make_snippet(doc, query_terms, phrase)
            results.append({
                'id': doc_id, 'title': doc['title'], 'url': doc['url'],
                'snippet': snippet, 'score': round(score, 3),
                'lang': doc['lang'], 'source': doc['source'],
            })

        elapsed = time.time() - start
        return {
            'results': results, 'total': total, 'time': round(elapsed, 4),
            'suggestion': suggestion, 'query': query, 'page': page,
            'per_page': per_page, 'pages': math.ceil(total / per_page) if total else 0,
        }

    def make_snippet(self, doc, query_terms, phrase=None, max_len=320):
        content = doc['content'] or ''
        # جمله‌بندی
        sentences = re.split(r'(?<=[.!؟?。])\s+|\n+', content)
        best = ''
        best_hits = -1
        for s in sentences:
            s_norm = normalize(s)
            hits = sum(1 for t in query_terms if t in s_norm)
            if phrase and phrase in s_norm:
                hits += 5
            if hits > best_hits:
                best_hits = hits
                best = s.strip()
        if not best or best_hits <= 0:
            best = content[:max_len].strip()
        if len(best) > max_len:
            # برش حول اولین برخورد
            low = normalize(best)
            pos = -1
            for t in query_terms:
                p = low.find(t)
                if p != -1:
                    pos = p
                    break
            if pos > 80:
                best = '…' + best[max(0, pos-80):pos-80+max_len]
            else:
                best = best[:max_len]
        # هایلایت
        for t in sorted(set(query_terms), key=len, reverse=True):
            # هایلایت با regex روی متن اصلی (حساس به حروف فارسی/انگلیسی)
            pattern = re.compile(re.escape(t), re.IGNORECASE)
            # برای فارسی نرمال‌سازی‌شده ممکن است دقیقاً پیدا نشود؛ تلاش دوم با فرم نرمال
            best = pattern.sub(lambda m: f'<mark>{m.group(0)}</mark>', best)
        return best

    def suggest(self, prefix, limit=8):
        prefix_norm = normalize(prefix).strip()
        if len(prefix_norm) < 1:
            return []
        # پیشوند روی توکن آخر
        parts = prefix_norm.split()
        last = parts[-1] if parts else ''
        if len(last) < 2:
            return []
        stemmed = stem(last)
        matches = [v for v in self.vocab if v.startswith(stemmed) or v.startswith(last)]
        # مرتب‌سازی بر اساس فرکانس (df)
        matches.sort(key=lambda v: len(self.inverted.get(v, {})), reverse=True)
        out = []
        base = ' '.join(parts[:-1])
        for m in matches[:limit]:
            out.append((base + ' ' + m).strip() if base else m)
        return out

    def did_you_mean(self, query_terms):
        corrected = []
        changed = False
        for term in query_terms:
            if term in self.vocab:
                corrected.append(term)
                continue
            best, best_dist = None, 3
            for v in self.vocab:
                if abs(len(v) - len(term)) > 2:
                    continue
                d = levenshtein(term, v)
                if d < best_dist:
                    best, best_dist = v, d
            if best:
                corrected.append(best)
                changed = True
            else:
                corrected.append(term)
        return ' '.join(corrected) if changed else None

    def stats(self):
        return {
            'documents': len(self.docs),
            'vocabulary': len(self.vocab),
            'total_words': self.total_len,
            'avg_doc_length': round(self.avg_len(), 1),
        }

    def save(self, path):
        data = {
            'next_id': self.next_id,
            'docs': list(self.docs.values()),
        }
        os.makedirs(os.path.dirname(path), exist_ok=True)
        with open(path, 'w', encoding='utf-8') as f:
            json.dump(data, f, ensure_ascii=False)

    @classmethod
    def load(cls, path):
        idx = cls()
        if not os.path.exists(path):
            return idx
        with open(path, 'r', encoding='utf-8') as f:
            data = json.load(f)
        idx.next_id = data.get('next_id', 1)
        for d in data.get('docs', []):
            # بازسازی ایندکس بدون تغییر id
            doc_id = d['id']
            full_text = f"{d['title']} {d['title']} {d['content']}"
            tokens = tokenize(full_text)
            tf = Counter(tokens)
            idx.docs[doc_id] = d
            idx.doc_len[doc_id] = len(tokens)
            idx.total_len += len(tokens)
            for term, count in tf.items():
                idx.inverted[term][doc_id] = count
                idx.vocab.add(term)
        return idx
