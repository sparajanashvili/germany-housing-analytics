"""Explore and understand the dataset"""
import pandas as pd
import sys

def explore_dataset():
    print("=" * 80)
    print("GERMAN HOUSING DATASET EXPLORATION")
    print("=" * 80)
    
    # Load dataset
    df = pd.read_csv('/app/data/immo_data.csv')
    
    print(f"\n📊 Dataset Shape: {df.shape[0]:,} rows × {df.shape[1]} columns")
    print(f"\n📁 File Size: {sys.getsizeof(df) / (1024*1024):.2f} MB in memory")
    
    print("\n📋 Column Overview:")
    print("-" * 80)
    print(f"{'Column Name':<30} {'Type':<15} {'Non-Null':<12} {'Null %'}")
    print("-" * 80)
    for col in df.columns:
        non_null = df[col].notna().sum()
        null_pct = (df[col].isna().sum() / len(df)) * 100
        print(f"{col:<30} {str(df[col].dtype):<15} {non_null:<12,} {null_pct:>6.1f}%")
    
    print("\n🌍 Geographic Distribution:")
    print("-" * 80)
    if 'regio1' in df.columns:
        print("\nTop 10 States (regio1):")
        print(df['regio1'].value_counts().head(10))
    
    if 'geo_krs' in df.columns:
        print("\n\nTop 15 Cities (geo_krs):")
        print(df['geo_krs'].value_counts().head(15))
        
        berlin_count = df[df['geo_krs'] == 'Berlin'].shape[0]
        print(f"\n🏙️  Berlin listings: {berlin_count:,} ({berlin_count/len(df)*100:.1f}% of total)")
    
    print("\n💰 Pricing Overview:")
    print("-" * 80)
    if 'baseRent' in df.columns:
        print(f"Base Rent (Kaltmiete):")
        print(df['baseRent'].describe())
    
    if 'totalRent' in df.columns:
        print(f"\nTotal Rent (Warmmiete):")
        print(df['totalRent'].describe())
    
    if 'livingSpace' in df.columns:
        print(f"\nLiving Space (sqm):")
        print(df['livingSpace'].describe())
    
    print("\n📅 Temporal Coverage:")
    print("-" * 80)
    if 'date' in df.columns:
        print(f"Date range: {df['date'].min()} to {df['date'].max()}")
        print(f"\nListings by month:")
        print(df['date'].value_counts().sort_index())
    
    print("\n🏠 Property Features:")
    print("-" * 80)
    if 'balcony' in df.columns:
        print(f"Balcony: {df['balcony'].value_counts().to_dict()}")
    if 'hasKitchen' in df.columns:
        print(f"Kitchen: {df['hasKitchen'].value_counts().to_dict()}")
    if 'lift' in df.columns:
        print(f"Elevator: {df['lift'].value_counts().to_dict()}")
    if 'garden' in df.columns:
        print(f"Garden: {df['garden'].value_counts().to_dict()}")
    
    print("\n" + "=" * 80)
    print("✅ Exploration complete!")
    print("=" * 80)

if __name__ == "__main__":
    explore_dataset()
