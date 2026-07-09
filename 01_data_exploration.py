import pandas as pd
import os

# ── Load all 3 datasets ──────────────────────────────
ev_sales = pd.read_csv("raw_data/india_ev_sales.csv")
charging = pd.read_csv("raw_data/india_charging_stations.csv")

# For Excel we need to check sheet names first
xl = pd.ExcelFile("raw_data/iea_global_ev_2025.xlsx")
print("IEA Sheet names:", xl.sheet_names)

# ── Quick peek at each dataset ───────────────────────
print("\n── India EV Sales ──")
print(ev_sales.shape)
print(ev_sales.head())
print(ev_sales.columns.tolist())

print("\n── India Charging Stations ──")
print(charging.shape)
print(charging.head())
print(charging.columns.tolist())

# ── Dig deeper ───────────────────────────────────────
print("\n── Unique States in EV Sales ──")
print(ev_sales['State/UT'].unique())

print("\n── Unique Vehicle Categories ──")
print(ev_sales['Vehicle_Category'].unique())

print("\n── Charging Stations - Unique States ──")
print(charging['state'].unique())

print("\n── Charging type values ──")
print(charging['type'].value_counts())

# ── IEA sheets we care about ─────────────────────────
iea_countries = pd.read_excel("raw_data/iea_global_ev_2025.xlsx", 
                               sheet_name="EV sales countries")
print("\n── IEA Countries sheet ──")
print(iea_countries.shape)
print(iea_countries.head())
print(iea_countries.columns.tolist())

iea_other = pd.read_excel("raw_data/iea_global_ev_2025.xlsx",
                           sheet_name="Other than sales and stock")
print("\n── IEA Other sheet ──")
print(iea_other.shape)
print(iea_other.head())
print(iea_other.columns.tolist())

# ── New state-wise EV sales dataset ──────────────────
ev_state = pd.read_csv("raw_data/india_ev_sales_state.csv")
print("\n── India EV Sales STATE-WISE ──")
print(ev_state.shape)
print(ev_state.head())
print(ev_state.columns.tolist())
print("\nUnique States:")
print(ev_state.iloc[:, 0].unique())