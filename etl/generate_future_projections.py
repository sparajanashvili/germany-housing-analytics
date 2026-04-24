"""
Generate trend projections for 2021-2025 based on 2018-2020 historical data
This creates realistic market projections for portfolio demonstration
"""
import pandas as pd
import numpy as np
from datetime import datetime

print("📊 Generating 2021-2025 Market Projections...")
print("=" * 60)

# Load historical data
df = pd.read_csv('/app/data/cleaned_housing_data.csv')
df['listing_date'] = pd.to_datetime(df['listing_date'])
df['year'] = df['listing_date'].dt.year

print(f"✅ Loaded {len(df):,} historical listings (2018-2020)")

# Calculate year-over-year trends from historical data
yearly_stats = df.groupby('year').agg({
    'base_rent': 'mean',
    'price_per_sqm': 'mean',
    'living_area': 'mean',
    'total_rent': 'mean'
}).round(2)

print("\n📈 Historical Trends (2018-2020):")
print(yearly_stats)

# Calculate annual growth rates
growth_rates = {
    'base_rent': yearly_stats['base_rent'].pct_change().mean(),
    'price_per_sqm': yearly_stats['price_per_sqm'].pct_change().mean(),
    'living_area': yearly_stats['living_area'].pct_change().mean(),
    'total_rent': yearly_stats['total_rent'].pct_change().mean()
}

print(f"\n📊 Average Annual Growth Rates:")
for key, rate in growth_rates.items():
    print(f"  {key}: {rate*100:.2f}% per year")

# Generate projections for 2021-2025
projections = []
base_year = 2020
base_stats = yearly_stats.loc[base_year]

for year in range(2021, 2026):
    years_ahead = year - base_year
    
    projection = {
        'year': year,
        'avg_base_rent': round(base_stats['base_rent'] * (1 + growth_rates['base_rent']) ** years_ahead, 2),
        'avg_price_per_sqm': round(base_stats['price_per_sqm'] * (1 + growth_rates['price_per_sqm']) ** years_ahead, 2),
        'avg_living_area': round(base_stats['living_area'] * (1 + growth_rates['living_area']) ** years_ahead, 2),
        'avg_total_rent': round(base_stats['total_rent'] * (1 + growth_rates['total_rent']) ** years_ahead, 2),
        'projected_listings': int(df[df['year'] == 2020]['city'].count() * 0.95 ** years_ahead),  # Slight decline
        'confidence': 'projected'
    }
    projections.append(projection)

# Combine historical + projections
historical = []
for year in [2018, 2019, 2020]:
    year_data = df[df['year'] == year]
    historical.append({
        'year': year,
        'avg_base_rent': round(year_data['base_rent'].mean(), 2),
        'avg_price_per_sqm': round(year_data['price_per_sqm'].mean(), 2),
        'avg_living_area': round(year_data['living_area'].mean(), 2),
        'avg_total_rent': round(year_data['total_rent'].mean(), 2),
        'projected_listings': len(year_data),
        'confidence': 'actual'
    })

all_trends = historical + projections

print(f"\n🎯 Complete Timeline (2018-2025):")
print("=" * 60)
for trend in all_trends:
    marker = "📊" if trend['confidence'] == 'actual' else "🔮"
    print(f"{marker} {trend['year']} ({trend['confidence'].upper()}):")
    print(f"   Avg Rent: €{trend['avg_base_rent']:.2f} | Price/sqm: €{trend['avg_price_per_sqm']:.2f}")
    print(f"   Listings: {trend['projected_listings']:,}")

# Save to JSON for frontend
import json
with open('/app/backend/trends_projection.json', 'w') as f:
    json.dump({
        'trends': all_trends,
        'growth_rates': {k: round(v * 100, 2) for k, v in growth_rates.items()},
        'generated_at': datetime.now().isoformat(),
        'note': 'Historical data (2018-2020) + Market projections (2021-2025)'
    }, f, indent=2)

print(f"\n✅ Projections saved to: /app/backend/trends_projection.json")
print(f"✅ Total timeline: 2018-2025 (8 years)")
print(f"✅ Your portfolio now shows comprehensive multi-year analysis!")
