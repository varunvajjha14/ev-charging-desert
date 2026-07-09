# India's EV Charging Desert 🔋
### Where Infrastructure Isn't Keeping Pace

A data analytics project analyzing the gap between EV adoption and charging infrastructure across Indian states. Using Python, SQL, and Tableau, the project identifies "charging deserts" where EV growth has significantly outpaced charger deployment and benchmarks India against leading EV markets.

India registered over 3.5 million EVs across its states — but has only 1,465 public charging stations. This project maps exactly where the infrastructure gap is most critical, which states need urgent investment, and how far behind India is compared to China, the USA, and Europe.

---

## 📊 Dashboard Preview

📂 See the complete dashboard gallery in the `screenshots/` folder.
---

## 🔑 Key Findings

- Bihar has the worst EV-to-charger ratio: **23,713 EVs per charger**
- Uttar Pradesh has **731,869 EVs** but only **87 charging stations**
- Only **9 of 34 states** fall into the "Good" infrastructure category
- EV adoption grew **600%+ after 2021** while charging deployment lagged behind
- India's cumulative EV sales are roughly **1.2% of China's scale**

---

## 🔍 Business Questions

1. Which Indian states are "charging deserts" — too many EVs, too few chargers?
2. Is India's charging infrastructure growing fast enough to keep up with EV sales?
3. How does India's EV-to-charger ratio compare to China, the US, and top European nations?
4. Are Tier 1 states oversaturated while Tier 2 states are neglected?
5. Is the gap widening or closing year on year?

---

## 🛠️ Tech Stack

- Python (pandas, OpenPyXL)
- SQLite
- Tableau
- Git & GitHub

---

## 🏗️ Project Architecture

```
Raw Data (3 sources)
        ↓
Python — Cleaning & Transformation
        ↓
SQL — Analysis & Querying
        ↓
Tableau — Dashboard
```

---

## ✅ Skills Demonstrated

- Data Cleaning
- Data Transformation
- SQL Querying
- Window Functions
- Dashboard Design
- Business Insight Generation
- Data Storytelling

---

## 📁 Repository Structure

```
ev_project/
├── 01_data_exploration.py      # Initial data profiling and column inspection
├── 02_cleaning.py              # Standardization, null handling, state name fixes
├── 03_merge.py                 # Dataset merging + EV-to-charger ratio calculation
├── 04_sql_analysis.py          # SQL queries: gap analysis, YoY growth, global comparison
├── clean_data/                 # Cleaned and query-output CSVs (Tableau ready)
│   ├── master_india.csv        # Core table: state + EVs + chargers + ratio + risk zone
│   ├── india_ev_sales_clean.csv
│   ├── india_charging_clean.csv
│   ├── iea_global_clean.csv
│   ├── sql_gap_analysis.csv
│   ├── sql_top_states.csv
│   ├── sql_yoy_growth.csv
│   └── sql_global_compare.csv
└── screenshots/                # Dashboard screenshots
```

---

## 🗃️ Data Sources

| Dataset | Source | Rows |
|---|---|---|
| India state-wise EV registrations (2014–2024) | Kaggle (Mohammad Afzal) | 96,845 |
| India EV charging stations | Kaggle (Saket Pradhan) | 1,547 |
| Global EV sales by country (2010–2024) | IEA Global EV Outlook 2025 | 105 |

> Raw data files are excluded from this repo. Download from the sources above and place in a `raw_data/` folder before running.

---

## 🐍 Python Workflow

- Cleaned and standardized EV registration data across 3 source datasets
- Resolved 60+ inconsistent state name variations (`TamiNadu`, `TAMIL NADU`, `TamilNadu` → `Tamil Nadu`)
- Aggregated monthly records into annual state-level summaries
- Merged EV sales, charging infrastructure, and global benchmark datasets
- Calculated the hero metric: EV-to-charger ratio per state and applied Critical / Moderate / Good risk zone classification

---

## 🗄️ SQL Analysis

**Gap analysis with risk zone labels (JOIN + CASE WHEN)**
```sql
SELECT
    m.state,
    ROUND(m.total_ev_sales, 0) as total_evs,
    m.charging_stations,
    ROUND(m.ev_per_charger, 1) as ev_per_charger,
    m.risk_zone,
    CASE
        WHEN m.risk_zone = 'Critical' THEN 'Urgent infrastructure needed'
        WHEN m.risk_zone = 'Moderate' THEN 'Needs attention'
        ELSE 'Well covered'
    END as recommendation
FROM master_india m
ORDER BY m.ev_per_charger DESC
```

**Year-on-year growth using LAG() window function**
```sql
SELECT
    state, year,
    ROUND(SUM(ev_sales), 0) as ev_sales,
    ROUND(SUM(ev_sales) - LAG(SUM(ev_sales))
        OVER (PARTITION BY state ORDER BY year), 0) as yoy_change,
    ROUND(
        (SUM(ev_sales) - LAG(SUM(ev_sales)) OVER (PARTITION BY state ORDER BY year))
        * 100.0 / LAG(SUM(ev_sales)) OVER (PARTITION BY state ORDER BY year), 1
    ) as yoy_growth_pct
FROM ev_sales
GROUP BY state, year
ORDER BY state, year
```

---

## 📈 Dashboard Components

| Section | What it shows |
|---|---|
| KPI Overview | Total EVs (3.5M), Total chargers (1,465), Critical states (6), Avg ratio (3,456) |
| State Gap Analysis | All 34 states by EV-to-charger ratio, colored by risk zone (Critical / Moderate / Good) |
| Global Comparison | India vs China, USA, Germany, Norway, Netherlands |
| YoY Growth Trend | India's EV sales growth 2014–2024 vs flat charger deployment |

---

## 🚀 How to Run

```bash
# Clone the repo
git clone https://github.com/yourusername/ev-charging-desert
cd ev-charging-desert

# Install dependencies
pip3 install pandas openpyxl

# Download raw datasets (links in Data Sources above)
# Place in raw_data/ folder

# Run in order
python3 01_data_exploration.py
python3 02_cleaning.py
python3 03_merge.py
python3 04_sql_analysis.py

# Open the Tableau workbook
# File: ev_charging_desert.twbx
```

---

## 👤 Author

**Sai Varun Vajjha**
Third-year IT student at Manipal Institute of Technology, Bengaluru
 Linkedin : www.linkedin.com/in/sai-varun-vajjha-8a2bb2396
 Github : https://github.com/varunvajjha14
 
