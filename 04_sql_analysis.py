import pandas as pd
import sqlite3

# ── Connect to SQLite database (creates the file automatically) ──
conn = sqlite3.connect("ev_analysis.db")

# ── Load clean CSVs into SQL tables ─────────────────
ev = pd.read_csv("clean_data/india_ev_sales_clean.csv")
ch = pd.read_csv("clean_data/india_charging_clean.csv")
master = pd.read_csv("clean_data/master_india.csv")
iea = pd.read_csv("clean_data/iea_global_clean.csv")

ev.to_sql("ev_sales", conn, if_exists="replace", index=False)
ch.to_sql("charging_stations", conn, if_exists="replace", index=False)
master.to_sql("master_india", conn, if_exists="replace", index=False)
iea.to_sql("global_ev", conn, if_exists="replace", index=False)

print("✓ All tables loaded into SQLite")

# ════════════════════════════════════════════════════
# QUERY 1 — Top 10 states by total EV sales
# ════════════════════════════════════════════════════
q1 = pd.read_sql_query("""
    SELECT 
        state,
        ROUND(SUM(ev_sales), 0) as total_ev_sales,
        COUNT(DISTINCT year) as years_active
    FROM ev_sales
    GROUP BY state
    ORDER BY total_ev_sales DESC
    LIMIT 10
""", conn)

print("\n── Q1: Top 10 states by EV sales ──")
print(q1.to_string())

# ════════════════════════════════════════════════════
# QUERY 2 — JOIN ev sales + chargers + risk zone
# (the core gap analysis query)
# ════════════════════════════════════════════════════
q2 = pd.read_sql_query("""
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
""", conn)

print("\n── Q2: Full gap analysis with recommendations ──")
print(q2.to_string())

# ════════════════════════════════════════════════════
# QUERY 3 — Year on year EV growth per state
# (uses LAG window function)
# ════════════════════════════════════════════════════
q3 = pd.read_sql_query("""
    SELECT
        state,
        year,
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
    LIMIT 20
""", conn)

print("\n── Q3: Year-on-year growth using LAG() ──")
print(q3.to_string())

# ════════════════════════════════════════════════════
# QUERY 4 — Global comparison: EVs per charger by country
# ════════════════════════════════════════════════════
q4 = pd.read_sql_query("""
    SELECT
        country,
        ROUND(SUM(ev_sales), 0) as total_ev_sales,
        CASE
            WHEN country = 'India' THEN 'Focus country'
            WHEN country = 'China' THEN 'World leader'
            WHEN country = 'World' THEN 'Global total'
            ELSE 'Benchmark'
        END as country_role
    FROM global_ev
    WHERE year >= 2020
    GROUP BY country
    ORDER BY total_ev_sales DESC
""", conn)

print("\n── Q4: Global EV comparison (2020 onwards) ──")
print(q4.to_string())

# ── Save query results as CSVs for Power BI ─────────
q1.to_csv("clean_data/sql_top_states.csv", index=False)
q2.to_csv("clean_data/sql_gap_analysis.csv", index=False)
q3.to_csv("clean_data/sql_yoy_growth.csv", index=False)
q4.to_csv("clean_data/sql_global_compare.csv", index=False)

print("\n✓ All query results saved to clean_data/")
conn.close()