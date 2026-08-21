import json
import os
import requests
from requests.auth import HTTPBasicAuth
from urllib.parse import urlparse

LOGIN = os.environ.get("DATAFORSEO_LOGIN", "")
PASSWORD = os.environ.get("DATAFORSEO_PASSWORD", "")
AUTH = HTTPBasicAuth(LOGIN, PASSWORD)

ALLOWED_HOSTS = ["api.dataforseo.com"]

def validate_url(url):
    parsed = urlparse(url)
    if parsed.scheme not in ("http", "https"):
        raise ValueError(f"Invalid scheme: {parsed.scheme}")
    if parsed.hostname not in ALLOWED_HOSTS:
        raise ValueError(f"Host not allowed: {parsed.hostname}")
    return url

def get_serp(keyword, location_code=2360, language_code="id"):
    url = validate_url("https://api.dataforseo.com/v3/serp/google/organic/live/advanced")
    payload = [{"keyword": keyword, "location_code": location_code, "language_code": language_code, "device": "desktop", "depth": 10}]
    r = requests.post(url, auth=AUTH, json=payload)
    data = r.json()
    if data['tasks'] and data['tasks'][0]['result']:
        return data['tasks'][0]['result'][0]['items']
    return []

def get_backlinks(target, limit=10):
    url = validate_url("https://api.dataforseo.com/v3/backlinks/backlinks/live")
    payload = [{"target": target, "language_code": "id", "location_code": 2360, "limit": limit}]
    r = requests.post(url, auth=AUTH, json=payload)
    data = r.json()
    if data['tasks'] and data['tasks'][0]['result']:
        return data['tasks'][0]['result'][0]
    return None

def get_keywords_data(keyword, location_code=2360):
    url = validate_url("https://api.dataforseo.com/v3/keywords_data/google_ads/search_volume/live")
    payload = [{"keyword": keyword, "location_code": location_code, "language_code": "id"}]
    r = requests.post(url, auth=AUTH, json=payload)
    data = r.json()
    if data['tasks'] and data['tasks'][0]['result']:
        return data['tasks'][0]['result'][0]['items'][0]
    return None

keyword = "sewa coway"
print(f"=== ANALISIS KEYWORD: {keyword.upper()} ===\n")

print("1. Mengambil data keyword (Volume, CPC)...")
kw_data = get_keywords_data(keyword)
if kw_data:
    volume = kw_data.get('search_volume', 0)
    cpc = kw_data.get('cpc', 0)
    print(f"   Volume: {volume}/bulan")
    print(f"   CPC: ${cpc}")
else:
    volume = 0
    cpc = 0
    print("   Data tidak tersedia")

print("\n2. Mengambil SERP results...")
serp_items = get_serp(keyword)
organic_items = [item for item in serp_items if item.get('type') == 'organic']
print(f"   Total organic results: {len(organic_items)}")

print("\n3. Menganalisis setiap organic result...")
results = []
weak_dr_count = 0
weak_pr_count = 0
spammy_count = 0
forum_ugc_count = 0
partial_match_count = 0
exact_match_count = 0

for item in organic_items:
    domain = item.get('domain', '')
    title = item.get('title', '')
    url = item.get('url', '')

    if any(social in domain for social in ['instagram.com', 'tiktok.com', 'facebook.com', 'twitter.com', 'youtube.com']):
        continue

    print(f"\n   Menganalisis: {domain}")
    backlink_data = get_backlinks(domain, limit=5)

    if backlink_data and backlink_data.get('items'):
        items = backlink_data['items']
        avg_dr = sum(i['domain_from_rank'] for i in items) / len(items)
        avg_pr = sum(i['page_from_rank'] for i in items) / len(items)
        avg_spam = sum(i['backlink_spam_score'] for i in items) / len(items)

        trustflow_scores = []
        for i in items:
            domain_rank_norm = i['domain_from_rank'] / 500
            spam_factor = 1 - (i['backlink_spam_score'] / 100)
            ext_links_factor = 1 / (1 + i['page_from_external_links'] / 100)
            tf = domain_rank_norm * spam_factor * ext_links_factor
            trustflow_scores.append(tf)
        avg_trustflow = sum(trustflow_scores) / len(trustflow_scores) if trustflow_scores else 0

        platform_types = []
        for i in items:
            platform_types.extend(i.get('domain_from_platform_type', []))
        platform_types = list(set(platform_types))

        is_weak_dr = avg_dr < 20
        if is_weak_dr:
            weak_dr_count += 1

        is_weak_pr = avg_pr < 20
        if is_weak_pr:
            weak_pr_count += 1

        is_spammy = avg_spam > 30
        if is_spammy:
            spammy_count += 1

        is_forum_ugc = any(p in platform_types for p in ['forum', 'ugc', 'q&a'])
        if is_forum_ugc:
            forum_ugc_count += 1

        keyword_lower = keyword.lower()
        title_lower = title.lower()
        if keyword_lower in title_lower:
            exact_match_count += 1
        elif any(word in title_lower for word in keyword_lower.split()):
            partial_match_count += 1

        results.append({
            'domain': domain,
            'title': title[:80],
            'avg_dr': avg_dr,
            'avg_pr': avg_pr,
            'avg_spam': avg_spam,
            'avg_trustflow': avg_trustflow,
            'platform_types': platform_types,
            'is_weak_dr': is_weak_dr,
            'is_weak_pr': is_weak_pr,
            'is_spammy': is_spammy,
            'is_forum_ugc': is_forum_ugc
        })

        print(f"     DR: {avg_dr:.0f}, PR: {avg_pr:.0f}, Spam: {avg_spam:.0f}, TF: {avg_trustflow:.2f}")
        print(f"     Platform: {platform_types}")

print("\n4. Menghitung KGR...")
total_results = len(organic_items)
kgr = exact_match_count / total_results if total_results > 0 else 0
print(f"   Exact match titles: {exact_match_count}/{total_results}")
print(f"   KGR Score: {kgr:.2f}")

print("\n" + "=" * 60)
print("RINGKASAN ANALISIS KEYWORD")
print("=" * 60)
print(f"Keyword: {keyword}")
print(f"Volume: {volume}/bulan")
print(f"CPC: ${cpc}")
print(f"\nKompetisi di Halaman 1:")
print(f"  - Weak Websites (DR < 20): {weak_dr_count}")
print(f"  - Weak Pages (PR < 20): {weak_pr_count}")
print(f"  - Spammy Pages (Spam > 30): {spammy_count}")
print(f"  - Forum/UGC: {forum_ugc_count}")
print(f"  - Title Partial Match: {partial_match_count}")
print(f"  - Title Exact Match: {exact_match_count}")
print(f"\nKGR Score: {kgr:.2f}")
print(f"  - KGR < 0.25 = Low competition")
print(f"  - KGR 0.25-1.0 = Medium competition")
print(f"  - KGR > 1.0 = High competition")

print("\n" + "=" * 60)
print("DETAIL HASIL PER DOMAIN")
print("=" * 60)
for r in results:
    print(f"\n{r['domain']}")
    print(f"  Title: {r['title']}")
    print(f"  DR: {r['avg_dr']:.0f} {'WEAK' if r['is_weak_dr'] else ''}")
    print(f"  PR: {r['avg_pr']:.0f} {'WEAK' if r['is_weak_pr'] else ''}")
    print(f"  Spam: {r['avg_spam']:.0f} {'SPAMMY' if r['is_spammy'] else ''}")
    print(f"  TrustFlow: {r['avg_trustflow']:.2f}")
    print(f"  Platform: {r['platform_types']} {'FORUM/UGC' if r['is_forum_ugc'] else ''}")
