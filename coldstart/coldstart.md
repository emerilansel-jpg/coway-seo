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
Link Score = (Power × 0.40) + (Trust × 0.25) + (Diversity × 0.20) + (Opportunity × 0.15)
```

**Komponen:**
1. **Power (40%)** = Average DR / 500 — kekuatan domain berdasarkan backlinks
2. **Trust (25%)** = 1 - (Average Spam Score / 100) — kebersihan backlinks
3. **Diversity (20%)** = Unique Domains / Total Backlinks — variasi sumber backlinks
4. **Opportunity (15%)** = Weak Domains di Top 10 / 10 — LowFruits.io style (forum, Q&A, blog kecil)

**Ranking Kompetitor:**
| # | Domain | Power | Trust | Diversity | Opportunity | Link Score |
|---|---|---|---|---|---|---|
| 1 | coway.id | 0.51 | 1.00 | 0.24 | 0.00 | 50% |
| 2 | cowayofficial.id | 0.39 | 0.73 | 0.42 | 0.00 | 40% |
| 3 | coway-usa.com | 0.27 | 0.95 | 0.42 | 0.00 | 37% |
| 4 | cowayjkt.id | 0.32 | 0.59 | 0.88 | 0.00 | 34% |
| 5 | cowaystore-id.com | 0.32 | 0.45 | 0.97 | 0.00 | 30% |
| 6 | cowayid.id | 0.39 | 0.33 | 1.00 | 0.00 | 27% |

**DataForSEO Rank Info:**
- Domain Rank & Page Rank = based on Google PageRank algorithm principle
- DataForSEO calculates their OWN rank (not from Google)
- Skala: 0-1000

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

### Status:
- [x] Keyword research
- [x] Competition analysis
- [x] SERP analysis
- [x] Backlink data
- [x] Link score formula
- [x] API credentials saved
- [ ] Build website
- [ ] Write content
- [ ] Deploy to Cloudflare Pages

---
