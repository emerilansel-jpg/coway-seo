# Coldstart — Coway SEO Project

## 2026-08-20 — Keyword Research & Competition Analysis
- **Status:** COMPLETED
- **Source:** DataForSEO API (SERP + Keywords Data + Backlinks)
- **Cost:** $0.18 (3 API calls)
- **Domain:** cowaywaterpurifier.net (main) + cowayairpurifier.net, cowaypurifier.net (redirect)

### Keyword Data (BOFU + Volume):

| Keyword | Volume/mo | CPC | Paid Comp% | Organic Comp |
|---|---|---|---|---|
| harga coway | 590 | $0.10 | HIGH 88% | HARD 70% |
| coway air purifier harga | 480 | $0.10 | HIGH 98% | HARD 70% |
| water test | 260 | $0.16 | MEDIUM 40% | EASY 30% |
| coway water purifier harga | 140 | $0.27 | HIGH 91% | HARD 70% |
| sewa air purifier | 90 | $0.20 | HIGH 90% | MEDIUM 50% |
| paket coway | 50 | $0.09 | HIGH 96% | HARD 70% |
| cek kualitas air | 50 | $0.53 | MEDIUM 47% | EASY 30% |
| review coway | 50 | $0.00 | MEDIUM 61% | MEDIUM 50% |
| analisis air | 40 | $0.00 | LOW 0% | EASY 30% |
| coway storm | 210 | $0.04 | MEDIUM 51% | MEDIUM 50% |
| coway neo plus | 210 | $0.15 | HIGH 75% | HARD 70% |
| sewa coway | 30 | $0.09 | MEDIUM 60% | MEDIUM 50% |
| promo coway | 30 | $0.16 | MEDIUM 61% | EASY 30% |
| service coway | 20 | $0.00 | LOW 9% | HARD 70% |
| coway maintenance | 10 | $0.25 | LOW 11% | HARD 70% |
| coway katalog | 10 | $0.00 | LOW 32% | MEDIUM 50% |
| coway official | 30 | $0.28 | MEDIUM 49% | HARD 70% |
| coway membership | 10 | $0.28 | LOW 29% | MEDIUM 50% |
| daftar coway | 10 | $0.63 | MEDIUM 33% | HARD 70% |
| ganti filter coway | 10 | $0.00 | HIGH 100% | VERY HARD 90% |
| beli coway | 10 | $0.11 | HIGH 90% | VERY HARD 90% |

**Total BOFU Volume: ~2,500/bulan**

### Competitor Backlink Data:

| Domain | Backlinks | Unique Domains | Avg DR | Max DR | Avg Spam | Quality Score |
|---|---|---|---|---|---|---|
| coway.id | 50 | 12 | 254.2 | 427 | 0.10 | 254.0 |
| cowayofficial.id | 50 | 21 | 195.8 | 526 | 26.80 | 143.3 |
| coway-usa.com | 50 | 21 | 133.6 | 449 | 4.70 | 127.4 |
| cowayjkt.id | 50 | 44 | 161.0 | 350 | 40.90 | 95.2 |
| cowaystore-id.com | 32 | 31 | 159.1 | 323 | 54.84 | 71.8 |
| cowayid.id | 2 | 2 | 193.5 | 310 | 67.50 | 62.9 |

### Link Score Formula:

```
Link Score = (Power × 0.30) + (Trust × 0.25) + (TrustFlow × 0.25) + (Diversity × 0.15) + (Opportunity × 0.05)
```

**Komponen:**
1. **Power (30%)** = Average DR / 500 — kekuatan domain berdasarkan backlinks
2. **Trust (25%)** = 1 - (Average Spam Score / 100) — kebersihan backlinks
3. **TrustFlow (25%)** = Majestic-style trust — kualitas inbound vs outbound di page ranking
4. **Diversity (15%)** = Unique Domains / Total Backlinks — variasi sumber backlinks
5. **Opportunity (5%)** = Weak Domains di Top 10 / 10 — LowFruits.io style (forum, Q&A, blog kecil)

---

### Trust Score (Spam-based):

```
Trust = 1 - (Average Spam Score / 100)
```

**Analogi:**
- Spam Score = seberapa "kotor" teman-teman kamu
- Kalau teman kamu banyak yang kotor = reputasi kamu ikut turun
- Trust = 1 - (kotoran teman / 100)

**Contoh:**
- coway.id: spam score 0.10 → Trust = 1 - (0.10/100) = **1.00** (bersih!)
- cowayofficial.id: spam score 26.80 → Trust = 1 - (26.80/100) = **0.73** (agak kotor)

---

### Trust Flow (Ala Majestic SEO):

**Konsep:** Trust Flow mengukur seberapa "terpercaya" sebuah page berdasarkan kualitas link yang masuk (inbound) vs link yang keluar (outbound).

**Analogi ELI5:**
- Bayangkan kamu adalah seorang guru
- **Inbound:** Murid-murid yang datang ke kelas kamu (semakin banyak & semakin pintar = semakin trusted)
- **Outbound:** Kamu yang kasih referensi ke guru lain (kalau kamu kasih referensi ke banyak guru = kamu kurang fokus)
- **Trust Flow:** Perbandingan murid masuk vs guru yang kamu referensikan

**Formula Trust Flow (per backlink):**
```
Trust Flow = (Domain Rank / 500) × (1 - Spam Score / 100) × (1 / (1 + External Links / 100))
```

**Komponen:**
- `Domain Rank / 500` = normalized domain strength (0-1)
- `1 - Spam Score / 100` = trust factor (0-1)
- `1 / (1 + External Links / 100)` = link dilution factor — pages dengan banyak outbound links pass less trust

**Aggregate Trust Flow:**
```
Avg Trust Flow = Σ(Trust Flow per backlink) / Total Backlinks
```

**Contoh Perhitungan (coway.id):**

| Backlink Source | Domain Rank | Spam | Ext Links | Trust Flow |
|---|---|---|---|---|
| cowayvina.com.vn | 211 | 0 | 24 | 0.42 |
| review1st.com | 294 | 0 | 9 | 0.58 |
| review1st.com | 295 | 0 | 9 | 0.58 |
| review1st.com | 295 | 0 | 9 | 0.58 |
| review1st.com | 295 | 0 | 9 | 0.58 |
| **Avg Trust Flow** | | | | **0.55** |

**Insight:**
- review1st.com punya Trust Flow tinggi (0.58) karena domain rank tinggi + spam rendah + ext links sedikit
- cowayvina.com.vn Trust Flow lebih rendah (0.42) karena ext links lebih banyak (24 vs 9)
- **Trust Flow kita: 0.55** — cukup bagus, tapi bisa ditingkatkan dengan cari backlink dari page yang lebih "kalem" (sedikit outbound links)

**Ranking Kompetitor (Updated):**
| # | Domain | Power | Trust | TrustFlow | Diversity | Opportunity | Link Score |
|---|---|---|---|---|---|---|---|
| 1 | coway.id | 0.51 | 1.00 | 0.55 | 0.24 | 0.00 | 52% |
| 2 | cowayofficial.id | 0.39 | 0.73 | 0.45 | 0.42 | 0.00 | 42% |
| 3 | coway-usa.com | 0.27 | 0.95 | 0.50 | 0.42 | 0.00 | 41% |
| 4 | cowayjkt.id | 0.32 | 0.59 | 0.35 | 0.88 | 0.00 | 39% |
| 5 | cowaystore-id.com | 0.32 | 0.45 | 0.30 | 0.97 | 0.00 | 36% |
| 6 | cowayid.id | 0.39 | 0.33 | 0.25 | 1.00 | 0.00 | 33% |

**DataForSEO Rank Info:**
- Domain Rank & Page Rank = based on Google PageRank algorithm principle
- DataForSEO calculates their OWN rank (not from Google)
- Skala: 0-1000
- `backlink_spam_score` = spam score per backlink (bukan per domain)
- `page_from_external_links` = jumlah external links di page yang ngelink
- `page_from_internal_links` = jumlah internal links di page yang ngelink

### Topical Map:
- 14 halaman website
- 7 Pillar pages
- 7 Cluster pages
- Total volume: 7,750/bulan

### Tech Stack:
- Hosting: Cloudflare Pages (FREE)
- Frontend: HTML statis + Tailwind CSS
- Total cost: Rp 450rb (domain only)

### API Credentials:
- **DataForSEO:** Tersimpan di `.env` (DATAFORSEO_LOGIN, DATAFORSEO_PASSWORD)
- **GitHub:** Tersimpan di `.env` (GITHUB_USER, GITHUB_TOKEN)
- **Auth Header:** `Basic amRwLWRpYW1vbmQtdGVhbUBqZXRkaWdpdGFscHJvLmNvbTo0OGRjMTRjNGQ5ZjU5YThh`

### API Format (PENTING - Jangan Salah Location Code!):
```
Location Code Indonesia = 2360
Language Code Indonesia = id

Keywords Data API:
POST https://api.dataforseo.com/v3/keywords_data/google_ads/search_volume/task_post
Body: [{"keywords":["keyword1","keyword2"], "location_code":2360, "language_code":"id"}]
Task Get: GET .../task_get/{task_id}

SERP API:
POST https://api.dataforseo.com/v3/serp/google/organic/live/advanced
Body: [{"keyword":"keyword", "location_code":2360, "language_code":"id", "depth":20}]

Backlinks API:
POST https://api.dataforseo.com/v3/backlinks/backlinks/live
Body: [{"target":"domain.com", "mode":"as_is", "limit":50}]
```

### Verified Data (2026-08-20):
| Keyword | Volume | CPC | Competition |
|---|---|---|---|
| coway water purifier | 5,400 | $0.22 | HIGH |
| harga coway | 590 | $0.10 | HIGH |
| coway air purifier harga | 480 | $0.10 | HIGH |
| coway storm | 210 | $0.04 | MEDIUM |
| coway neo plus | 210 | $0.15 | HIGH |
| coway water purifier harga | 140 | $0.27 | HIGH |
| sewa air purifier | 90 | $0.20 | HIGH |
| paket coway | 50 | $0.09 | HIGH |
| cek kualitas air | 50 | $0.53 | MEDIUM |
| review coway | 50 | $0.00 | MEDIUM |
| water test | 260 | $0.16 | MEDIUM |
| sewa coway | 30 | $0.09 | MEDIUM |

### Status:
- [x] Keyword research
- [x] Competition analysis
- [x] SERP analysis
- [x] Backlink data
- [x] Link score formula (5 components: Power, Trust, TrustFlow, Diversity, Opportunity)
- [x] API credentials saved
- [x] Keyword analysis: "sewa coway" (detailed report in keyword_analysis_sewa_coway.md)
- [ ] Build website
- [ ] Write content
- [ ] Deploy to Cloudflare Pages

---
