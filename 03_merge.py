import pandas as pd
import os

os.makedirs("clean_data", exist_ok=True)

# ── Load cleaned files ───────────────────────────────
ev = pd.read_csv("clean_data/india_ev_sales_clean.csv")
ch = pd.read_csv("clean_data/india_charging_clean.csv")

# ── Total EV sales per state (across all years and categories) ──
ev_total = ev.groupby('state')['ev_sales'].sum().reset_index()
ev_total.columns = ['state', 'total_ev_sales']

# ── Merge EV sales + charging stations on state ──────
master = pd.merge(ev_total, ch, on='state', how='left')
master['charging_stations'] = master['charging_stations'].fillna(0)

# ── Calculate the hero metric: EV to Charger ratio ───
master['ev_per_charger'] = (
    master['total_ev_sales'] / master['charging_stations'].replace(0, 1)
).round(1)

# ── Risk zone classification ─────────────────────────
def risk_zone(ratio):
    if ratio > 5000:
        return 'Critical'
    elif ratio > 1000:
        return 'Moderate'
    else:
        return 'Good'

master['risk_zone'] = master['ev_per_charger'].apply(risk_zone)

print("── Master India Table ──")
print(master.sort_values('ev_per_charger', ascending=False).head(15))
print("\nRisk zone breakdown:")
print(master['risk_zone'].value_counts())

master.to_csv("clean_data/master_india.csv", index=False)
print("\n✓ Saved master_india.csv")