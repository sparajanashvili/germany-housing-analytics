"""Clean and transform the raw dataset for analytics"""
import pandas as pd
import numpy as np
from datetime import datetime
import json

def clean_and_transform():
    print("\n" + "="*80)
    print("STEP 1: LOADING RAW DATA")
    print("="*80)
    
    df = pd.read_csv('/app/data/immo_data.csv')
    initial_rows = len(df)
    print(f"✓ Loaded {initial_rows:,} rows")
    
    print("\n" + "="*80)
    print("STEP 2: CLEANING & TRANSFORMING")
    print("="*80)
    
    # Create cleaned dataframe with renamed columns
    cleaned_df = pd.DataFrame()
    
    # Location fields
    cleaned_df['state'] = df['regio1']
    cleaned_df['city'] = df['geo_krs']
    cleaned_df['postal_code'] = df['geo_plz'].astype(str) if 'geo_plz' in df.columns else None
    cleaned_df['district'] = df.get('regio3', None)
    
    # Pricing fields (convert to float, handle missing)
    cleaned_df['base_rent'] = pd.to_numeric(df['baseRent'], errors='coerce')
    cleaned_df['total_rent'] = pd.to_numeric(df['totalRent'], errors='coerce')
    cleaned_df['service_charge'] = pd.to_numeric(df['serviceCharge'], errors='coerce')
    
    # Property details
    cleaned_df['living_area'] = pd.to_numeric(df['livingSpace'], errors='coerce')
    cleaned_df['rooms'] = pd.to_numeric(df['noRooms'], errors='coerce')
    cleaned_df['floor'] = df.get('floor', None)
    cleaned_df['property_type'] = df.get('typeOfFlat', None)
    cleaned_df['property_condition'] = df.get('condition', None)
    cleaned_df['year_constructed'] = pd.to_numeric(df['yearConstructed'], errors='coerce')
    cleaned_df['heating_type'] = df.get('heatingType', None)
    
    # Amenities (convert to boolean)
    cleaned_df['has_kitchen'] = df['hasKitchen'].map({'TRUE': True, 'FALSE': False, True: True, False: False})
    cleaned_df['has_balcony'] = df['balcony'].map({'TRUE': True, 'FALSE': False, True: True, False: False})
    cleaned_df['has_garden'] = df.get('garden', 'FALSE').map({'TRUE': True, 'FALSE': False, True: True, False: False})
    cleaned_df['has_elevator'] = df.get('lift', 'FALSE').map({'TRUE': True, 'FALSE': False, True: True, False: False})
    cleaned_df['has_cellar'] = df.get('cellar', 'FALSE').map({'TRUE': True, 'FALSE': False, True: True, False: False})
    cleaned_df['pets_allowed'] = df.get('petsAllowed', None)
    cleaned_df['newly_constructed'] = df.get('newlyConst', 'FALSE').map({'TRUE': True, 'FALSE': False, True: True, False: False})
    
    # Computed field: price per sqm
    cleaned_df['price_per_sqm'] = cleaned_df['base_rent'] / cleaned_df['living_area']
    
    # Date field
    if 'date' in df.columns:
        cleaned_df['listing_date'] = pd.to_datetime(df['date'], format='%b%y', errors='coerce')
    
    # Keep raw data as JSON for reference
    cleaned_df['raw_data'] = df.apply(lambda row: json.dumps(row.to_dict(), default=str), axis=1)
    
    print(f"✓ Transformed {len(cleaned_df.columns)} columns")
    
    print("\n" + "="*80)
    print("STEP 3: DATA QUALITY FILTERS")
    print("="*80)
    
    # Remove rows with critical missing values
    before = len(cleaned_df)
    cleaned_df = cleaned_df[
        cleaned_df['base_rent'].notna() & 
        (cleaned_df['base_rent'] > 0) &
        cleaned_df['living_area'].notna() &
        (cleaned_df['living_area'] > 0) &
        cleaned_df['city'].notna()
    ]
    removed = before - len(cleaned_df)
    print(f"✓ Removed {removed:,} rows with missing critical data")
    
    # Remove outliers (reasonable rent range: 100-10000 EUR, area: 10-500 sqm)
    before = len(cleaned_df)
    cleaned_df = cleaned_df[
        (cleaned_df['base_rent'] >= 100) &
        (cleaned_df['base_rent'] <= 10000) &
        (cleaned_df['living_area'] >= 10) &
        (cleaned_df['living_area'] <= 500)
    ]
    removed = before - len(cleaned_df)
    print(f"✓ Removed {removed:,} outlier rows")
    
    print(f"\n✓ Final cleaned dataset: {len(cleaned_df):,} rows ({len(cleaned_df)/initial_rows*100:.1f}% retained)")
    
    print("\n" + "="*80)
    print("STEP 4: SAVING CLEANED DATA")
    print("="*80)
    
    # Save to CSV
    output_path = '/app/data/cleaned_housing_data.csv'
    cleaned_df.to_csv(output_path, index=False)
    print(f"✓ Saved to: {output_path}")
    
    # Print summary statistics
    print("\n" + "="*80)
    print("CLEANED DATA SUMMARY")
    print("="*80)
    print(f"\nTotal listings: {len(cleaned_df):,}")
    print(f"\nTop 10 cities:")
    print(cleaned_df['city'].value_counts().head(10))
    print(f"\nBerlin listings: {len(cleaned_df[cleaned_df['city'] == 'Berlin']):,}")
    print(f"\nRent statistics (EUR):")
    print(cleaned_df['base_rent'].describe())
    print(f"\nArea statistics (sqm):")
    print(cleaned_df['living_area'].describe())
    print(f"\nPrice per sqm (EUR):")
    print(cleaned_df['price_per_sqm'].describe())
    
    return cleaned_df

if __name__ == "__main__":
    clean_and_transform()
