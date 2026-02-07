# Fundamental Stock Screener (Free-first Blueprint + Prototype)

This repository now includes:
1. A **free prototype web app** (`app.py`) built with Python HTTP server + HTML/JS.
2. A **detailed plan** to build a production-ready stock screener focused only on **fundamental analysis by sector**.
3. A practical **Excel vs Python website** comparison and recommendation.

---

## 1) Goal

Build a stock screener that aggregates financial statements and key fundamental ratios from multiple sources into one dashboard, with sector-aware analysis for:

- Financials (banks/NBFCs)
- Consumer discretionary
- Insurance
- Pharma
- Manufacturing
- Industrials
- Speciality chemicals
- Energy

The product should support:

- Filtering by valuation, profitability, growth, leverage, quality
- Sector-specific KPIs
- Scoring/ranking model
- Visual front-end for quick decision support
- Fully free prototype stack

---

## 2) Free architecture (prototype to scalable)

### Data layer (free)

- **Primary**: Public APIs / open datasets where legally allowed.
- **Secondary**: HTML scraping with rate limiting and legal compliance.
- **Storage**:
  - Prototype: `SQLite` (free, no setup)
  - Scalable free-tier: `PostgreSQL` (Neon/Supabase free tier)

### ETL / ingestion

- Python scripts scheduled daily.
- Steps:
  1. Fetch raw data (income statement, balance sheet, cash flow, price, shareholding).
  2. Clean and normalize fields across providers.
  3. Compute standardized ratios and sector-specific ratios.
  4. Persist snapshots + latest derived metrics.

### Backend API

- `FastAPI` service exposing:
  - `/companies`
  - `/metrics`
  - `/screen`
  - `/sectors/{name}`
  - `/scores`

### Frontend

- Prototype: pure Python HTTP server + HTML/JS (zero dependency)
- Upgrade path: `React + Next.js` with charts

### Scheduling and automation

- `GitHub Actions` cron jobs for nightly refresh.
- Optional data quality checks before publish.

### Hosting (free)

- UI: Static frontend + Python server on Render/Fly.io free tier or local hosting
- API: Render/Railway free tier (availability may vary)
- DB: Neon/Supabase free tier

---

## 3) Sector-wise fundamental model (what to compute)

### Common metrics for all sectors

- Market cap
- Enterprise value
- P/E, P/B, EV/EBITDA
- ROE, ROCE, ROA
- Debt/Equity, Interest coverage
- Revenue CAGR (3Y/5Y)
- PAT CAGR (3Y/5Y)
- OCF/PAT, FCF trend
- Promoter/institutional holding trend

### Financials (Banks/NBFC)

- Net interest margin (NIM)
- CASA ratio (banks)
- GNPA / NNPA
- Provision coverage ratio (PCR)
- Capital adequacy (CAR)
- Cost-to-income
- Credit growth and deposit growth

### Insurance

- Solvency ratio
- Persistency ratio
- VNB margin
- APE growth
- Claims ratio (as relevant)

### Pharma

- R&D % of sales
- US/ROW mix
- ANDA pipeline indicators (if legally available)
- Gross margin and EBITDA margin trends
- Regulatory observations/events tagging

### Manufacturing / Industrials

- Capacity utilization proxy
- Order book to sales
- Working capital cycle
- EBITDA margin expansion
- Asset turnover

### Speciality chemicals

- Product mix and export intensity
- Raw material sensitivity
- Client concentration risk proxy
- Operating leverage trend

### Energy

- Realization trends
- Production growth
- Reserve replacement proxies (if available)
- Refining/marketing margins (sub-sector specific)

---

## 4) Scoring framework

Use a weighted score from 0–100 with two layers:

1. **Global score** (common factors)
   - Value (25%)
   - Quality (25%)
   - Growth (25%)
   - Leverage/solvency (15%)
   - Cash conversion (10%)

2. **Sector overlay** (20–40% adjustment)
   - Inject sector KPIs to avoid one-size-fits-all bias.

Output:

- Total score
- Percentile within sector
- Reason codes (top positive/negative drivers)

---

## 5) Prototype in this repository

### Run locally

```bash
python app.py
```


### Troubleshooting

- If you see **Not found**, open exactly: `http://127.0.0.1:8000/` or `http://127.0.0.1:8000/index.html`.
- Health check endpoint: `http://127.0.0.1:8000/health`.

### What the prototype demonstrates

- Sector filters
- Fundamental filters (P/E, ROE, Debt/Equity)
- Auto-generated fundamental score
- Tabular view + score chart

This is intentionally a thin UI prototype so you can validate user workflow before building full ETL and API services.

---

## 6) Excel vs Python website (which works better?)

## Excel-first approach

### Pros

- Very quick for manual exploration.
- Easy for non-programmers.
- Strong for ad-hoc what-if analysis.

### Cons

- Hard to maintain at scale across hundreds/thousands of companies.
- Fragile formulas and copy/paste risk.
- Difficult automated ingestion and reproducibility.
- Poor multi-user web deployment.

## Python website approach

### Pros

- Automated pipelines and nightly refresh.
- Reproducible calculations and cleaner audit trail.
- Better scalability for sector-specific models.
- Easier to publish web UI for multiple users.
- Integrates with charts, alerts, and APIs.

### Cons

- Initial setup complexity is higher.
- Requires coding and deployment discipline.

## Recommendation

- Use **Excel only as a temporary validation workbook** for formulas.
- Build the product as a **Python website** (zero-dependency prototype first, FastAPI + React later).

Why: your requirement is multi-source ingestion + sector-aware scoring + web visualization, which is fundamentally an automated data engineering + web app problem where Python clearly outperforms Excel in reliability and scalability.

---

## 7) Compliance and quality checklist

Before production usage, ensure:

- Data source terms permit your usage.
- Rate limiting and retry policies are implemented.
- Every metric has a formula dictionary and lineage.
- Point-in-time snapshots are stored (avoid look-ahead bias).
- Unit tests for ratio calculations and scoring.
- Basic observability (job status, stale-data alerts).

---

## 8) Suggested next milestones

1. Finalize legal data sources by region/exchange.
2. Build ingestion connectors for 20–50 pilot companies.
3. Implement ratio library and sector overlays.
4. Add backtesting/report cards for screen outcomes.
5. Launch internal MVP for feedback.
