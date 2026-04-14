"""
Generate static JSON cache for fast API responses
This bypasses slow PostgreSQL aggregation queries
"""
import json
import pandas as pd

# Read the cleaned CSV (already processed)
df = pd.read_csv('/app/data/cleaned_housing_data.csv')

print(f"Loaded {len(df):,} listings from CSV")

# 1. Overview Stats
overview = {
    "total_listings": len(df),
    "avg_base_rent": round(df['base_rent'].mean(), 2),
    "median_base_rent": round(df['base_rent'].median(), 2),
    "avg_living_area": round(df['living_area'].mean(), 2),
    "avg_price_per_sqm": round(df['price_per_sqm'].mean(), 2),
    "cities_count": df['city'].nunique()
}

# 2. Top Cities Stats
cities = df.groupby('city').agg({
    'base_rent': ['count', 'mean', 'median'],
    'living_area': 'mean',
    'price_per_sqm': 'mean'
}).round(2)
cities.columns = ['listings_count', 'avg_rent', 'median_rent', 'avg_area', 'avg_price_sqm']
cities = cities.sort_values('listings_count', ascending=False).head(15)
cities_list = [
    {
        "city": city,
        "listings_count": int(row['listings_count']),
        "avg_rent": float(row['avg_rent']),
        "median_rent": float(row['median_rent']),
        "avg_area": float(row['avg_area']),
        "avg_price_sqm": float(row['avg_price_sqm'])
    }
    for city, row in cities.iterrows()
]

# 3. Berlin Districts
berlin_df = df[df['city'] == 'Berlin']
districts = berlin_df.groupby('district').agg({
    'base_rent': ['count', 'mean'],
    'living_area': 'mean',
    'price_per_sqm': 'mean'
}).round(2)
districts.columns = ['listings_count', 'avg_rent', 'avg_area', 'avg_price_sqm']
districts = districts[districts['listings_count'] >= 10].sort_values('listings_count', ascending=False).head(20)
districts_list = [
    {
        "district": district,
        "listings_count": int(row['listings_count']),
        "avg_rent": float(row['avg_rent']),
        "avg_area": float(row['avg_area']),
        "avg_price_sqm": float(row['avg_price_sqm'])
    }
    for district, row in districts.iterrows()
]

# 4. Property Types (Berlin)
property_types = berlin_df['property_type'].value_counts().head(10)
total = len(berlin_df)
property_types_list = [
    {
        "property_type": ptype,
        "count": int(count),
        "percentage": round((count / total) * 100, 2)
    }
    for ptype, count in property_types.items()
]

# 5. Rent Distribution (Berlin)
bins = [0, 300, 500, 750, 1000, 1500, 2000, 10000]
labels = ['< 300', '300-500', '500-750', '750-1000', '1000-1500', '1500-2000', '> 2000']
berlin_df['rent_range'] = pd.cut(berlin_df['base_rent'], bins=bins, labels=labels)
rent_dist = berlin_df['rent_range'].value_counts().sort_index()
rent_dist_list = [
    {"rent_range": str(rng), "count": int(count)}
    for rng, count in rent_dist.items()
]

# Save all to JSON
cache = {
    "overview": overview,
    "cities": cities_list,
    "berlin_districts": districts_list,
    "property_types_berlin": property_types_list,
    "rent_distribution_berlin": rent_dist_list
}

with open('/app/backend/stats_cache.json', 'w') as f:
    json.dump(cache, f, indent=2)

print("✅ Stats cache created successfully!")
print(f"   Overview: {overview}")
print(f"   Cities: {len(cities_list)}")
print(f"   Berlin districts: {len(districts_list)}")
