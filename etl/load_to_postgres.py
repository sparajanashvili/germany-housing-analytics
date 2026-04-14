"""Load cleaned data into PostgreSQL database"""
import pandas as pd
import asyncio
from sqlalchemy import text
import sys
sys.path.append('/app/backend')

from database import engine, Base, ASYNC_DATABASE_URL
from models import Listing
import uuid

async def create_tables():
    """Create all tables using Alembic migrations"""
    print("\n" + "="*80)
    print("CREATING DATABASE SCHEMA")
    print("="*80)
    print(f"Database: {ASYNC_DATABASE_URL.split('@')[1].split('/')[0]}")
    
    async with engine.begin() as conn:
        # Drop existing tables for fresh start
        await conn.execute(text("DROP TABLE IF EXISTS listings CASCADE"))
        print("✓ Dropped existing tables")
        
        # Create tables from models
        await conn.run_sync(Base.metadata.create_all)
        print("✓ Created tables from models")
    
    print("✓ Schema ready!")

async def load_data():
    """Load cleaned CSV data into PostgreSQL"""
    print("\n" + "="*80)
    print("LOADING DATA INTO POSTGRESQL")
    print("="*80)
    
    # Read cleaned CSV
    csv_path = '/app/data/cleaned_housing_data.csv'
    print(f"Reading: {csv_path}")
    df = pd.read_csv(csv_path)
    print(f"✓ Loaded {len(df):,} rows from CSV")
    
    # Prepare data for insertion
    records = []
    for idx, row in df.iterrows():
        record = {
            'id': str(uuid.uuid4()),
            'city': row.get('city'),
            'state': row.get('state'),
            'postal_code': str(row.get('postal_code')) if pd.notna(row.get('postal_code')) else None,
            'district': row.get('district') if pd.notna(row.get('district')) else None,
            'base_rent': float(row['base_rent']) if pd.notna(row['base_rent']) else None,
            'total_rent': float(row['total_rent']) if pd.notna(row['total_rent']) else None,
            'service_charge': float(row['service_charge']) if pd.notna(row['service_charge']) else None,
            'living_area': float(row['living_area']) if pd.notna(row['living_area']) else None,
            'rooms': float(row['rooms']) if pd.notna(row['rooms']) else None,
            'floor': str(row['floor']) if pd.notna(row['floor']) else None,
            'property_type': str(row['property_type']) if pd.notna(row['property_type']) else None,
            'property_condition': str(row['property_condition']) if pd.notna(row['property_condition']) else None,
            'year_constructed': int(row['year_constructed']) if pd.notna(row['year_constructed']) else None,
            'heating_type': str(row['heating_type']) if pd.notna(row['heating_type']) else None,
            'has_kitchen': bool(row['has_kitchen']) if pd.notna(row['has_kitchen']) else False,
            'has_balcony': bool(row['has_balcony']) if pd.notna(row['has_balcony']) else False,
            'has_garden': bool(row['has_garden']) if pd.notna(row['has_garden']) else False,
            'has_elevator': bool(row['has_elevator']) if pd.notna(row['has_elevator']) else False,
            'price_per_sqm': float(row['price_per_sqm']) if pd.notna(row['price_per_sqm']) else None,
            'listing_date': pd.to_datetime(row['listing_date']) if pd.notna(row.get('listing_date')) else None,
            'raw_data': str(row.get('raw_data')) if pd.notna(row.get('raw_data')) else None,
        }
        records.append(record)
        
        if (idx + 1) % 10000 == 0:
            print(f"  Prepared {idx + 1:,} records...")
    
    print(f"✓ Prepared {len(records):,} records for insertion")
    
    # Bulk insert in batches
    batch_size = 1000
    total_inserted = 0
    
    async with engine.begin() as conn:
        for i in range(0, len(records), batch_size):
            batch = records[i:i + batch_size]
            
            # Build INSERT statement
            await conn.execute(
                text("""
                    INSERT INTO listings (
                        id, city, state, postal_code, district,
                        base_rent, total_rent, service_charge,
                        living_area, rooms, floor, property_type, property_condition,
                        year_constructed, heating_type,
                        has_kitchen, has_balcony, has_garden, has_elevator,
                        price_per_sqm, listing_date, raw_data
                    ) VALUES (
                        :id, :city, :state, :postal_code, :district,
                        :base_rent, :total_rent, :service_charge,
                        :living_area, :rooms, :floor, :property_type, :property_condition,
                        :year_constructed, :heating_type,
                        :has_kitchen, :has_balcony, :has_garden, :has_elevator,
                        :price_per_sqm, :listing_date, :raw_data
                    )
                """),
                batch
            )
            total_inserted += len(batch)
            print(f"  Inserted {total_inserted:,} / {len(records):,} records ({total_inserted/len(records)*100:.1f}%)")
    
    print(f"\n✓ Successfully inserted {total_inserted:,} listings!")
    
    # Verify insertion
    async with engine.connect() as conn:
        result = await conn.execute(text("SELECT COUNT(*) FROM listings"))
        count = result.scalar()
        print(f"✓ Verified: {count:,} rows in database")
        
        # Sample query
        result = await conn.execute(text("""
            SELECT city, COUNT(*) as count, 
                   ROUND(AVG(base_rent)::numeric, 2) as avg_rent,
                   ROUND(AVG(living_area)::numeric, 2) as avg_area
            FROM listings 
            GROUP BY city 
            ORDER BY count DESC 
            LIMIT 10
        """))
        
        print("\n" + "="*80)
        print("TOP 10 CITIES IN DATABASE")
        print("="*80)
        print(f"{'City':<20} {'Listings':<12} {'Avg Rent (€)':<15} {'Avg Area (m²)'}")
        print("-"*80)
        for row in result:
            print(f"{row[0]:<20} {row[1]:<12,} {row[2]:<15} {row[3]}")

async def main():
    print("\n" + "#"*80)
    print("# GERMAN HOUSING DATA - POSTGRESQL LOADER")
    print("#"*80)
    
    try:
        await create_tables()
        await load_data()
        
        print("\n" + "="*80)
        print("✅ DATA LOADING COMPLETE!")
        print("="*80)
        
    except Exception as e:
        print(f"\n❌ ERROR: {str(e)}")
        import traceback
        traceback.print_exc()
        raise
    finally:
        await engine.dispose()

if __name__ == "__main__":
    asyncio.run(main())
