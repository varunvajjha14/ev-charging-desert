import pandas as pd
import os

# ── Create output folder ─────────────────────────────
os.makedirs("clean_data", exist_ok=True)

# ════════════════════════════════════════════════════
# DATASET 1 — India State-wise EV Sales
# ════════════════════════════════════════════════════
ev = pd.read_csv("raw_data/india_ev_sales_state.csv")

# Keep only relevant vehicle categories
ev = ev[ev['Vehicle_Category'].isin(['2-Wheelers', '3-Wheelers', '4-Wheelers', 'Bus'])]

# Drop rows where EV sales is 0 or null
ev = ev[ev['EV_Sales_Quantity'] > 0]
ev = ev.dropna(subset=['State', 'EV_Sales_Quantity'])

# Standardize state names
state_map = {
    'Andaman & Nicobar Island': 'Andaman & Nicobar',
    'Dadra and Nagar Haveli and Daman and Diu': 'Dadra & NH',
    'Jammu and Kashmir': 'Jammu & Kashmir',
}
ev['State'] = ev['State'].str.strip().replace(state_map)

# Keep only useful columns
ev = ev[['Year', 'Month_Name', 'State', 'Vehicle_Category', 'Vehicle_Type', 'EV_Sales_Quantity']]

# Group by Year + State + Vehicle_Category for annual summary
ev_annual = ev.groupby(['Year', 'State', 'Vehicle_Category'])['EV_Sales_Quantity'].sum().reset_index()
ev_annual.columns = ['year', 'state', 'vehicle_category', 'ev_sales']

print("── Cleaned EV Sales ──")
print(ev_annual.shape)
print(ev_annual.head(10))

ev_annual.to_csv("clean_data/india_ev_sales_clean.csv", index=False)
print("✓ Saved india_ev_sales_clean.csv")

# ════════════════════════════════════════════════════
# DATASET 2 — India Charging Stations
# ════════════════════════════════════════════════════
ch = pd.read_csv("raw_data/india_charging_stations.csv")

# Standardize messy state names
state_clean_map = {
    'TamilNadu': 'Tamil Nadu', 'TamiNadu': 'Tamil Nadu', 'TAMIL NADU': 'Tamil Nadu',
    'Uttrakhand': 'Uttarakhand', 'Uttarkhand': 'Uttarakhand', 'Uttarakhand ': 'Uttarakhand',
    'WestBengal': 'West Bengal',
    'Harayana': 'Haryana',
    'AndhraPradesh': 'Andhra Pradesh', 'Andhra pradesh': 'Andhra Pradesh',
    'Andra Pradesh': 'Andhra Pradesh', 'Andhra Pradesh ': 'Andhra Pradesh',
    'Maharashra': 'Maharashtra',
    'Pondicherry': 'Puducherry',
    'Jammu & Kashmir': 'Jammu & Kashmir', 'Jammu and Kashmir': 'Jammu & Kashmir',
    'PUNJAB': 'Punjab',
    'TELENGANA': 'Telangana',
    'Karala': 'Kerala',
    'Hyderabadu00a0': 'Telangana',
    'Chattisgarh': 'Chhattisgarh', 'chattisgarh': 'Chhattisgarh',
    'Delhi NCR': 'Delhi',
    'Bhubhaneswar': 'Odisha',
    'Chikhali': 'Maharashtra',
    'Hisar': 'Haryana',
    'Limbdi': 'Gujarat',
    'Ernakulam': 'Kerala',
    'Kochi': 'Kerala',
    'Jajpur': 'Odisha',
    'Rajahmundry': 'Andhra Pradesh',
    'Jammu': 'Jammu & Kashmir',
    'Hyderabad': 'Telangana',
    'Andaman': 'Andaman & Nicobar',
}
ch['state'] = ch['state'].str.strip().replace(state_clean_map)

# Count stations per state
ch_state = ch.groupby('state').size().reset_index()
ch_state.columns = ['state', 'charging_stations']

print("\n── Cleaned Charging Stations ──")
print(ch_state.shape)
print(ch_state.sort_values('charging_stations', ascending=False).head(10))

ch_state.to_csv("clean_data/india_charging_clean.csv", index=False)
print("✓ Saved india_charging_clean.csv")

# ════════════════════════════════════════════════════
# DATASET 3 — IEA Global EV Data
# ════════════════════════════════════════════════════
iea = pd.read_excel("raw_data/iea_global_ev_2025.xlsx",
                    sheet_name="EV sales countries",
                    header=7)

# First column is country, rest are years
iea.columns = ['country'] + [str(c) for c in iea.columns[1:]]
iea = iea.dropna(subset=['country'])
iea = iea[iea['country'].str.strip() != '']

# Filter only countries we care about
countries = ['India', 'China', 'USA', 'United States', 'Netherlands', 'Norway', 'Germany', 'World']
iea_filtered = iea[iea['country'].isin(countries)]

# Melt to long format
year_cols = [c for c in iea_filtered.columns if c.isdigit()]
iea_long = iea_filtered.melt(id_vars='country', value_vars=year_cols,
                              var_name='year', value_name='ev_sales')
iea_long['year'] = iea_long['year'].astype(int)
iea_long = iea_long.dropna(subset=['ev_sales'])
iea_long['ev_sales'] = pd.to_numeric(iea_long['ev_sales'], errors='coerce')

print("\n── Cleaned IEA Global Data ──")
print(iea_long.shape)
print(iea_long.head(10))

iea_long.to_csv("clean_data/iea_global_clean.csv", index=False)
print("✓ Saved iea_global_clean.csv")

print("\n✅ All cleaning done! Check your clean_data/ folder.")