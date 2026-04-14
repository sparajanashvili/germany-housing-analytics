"""
POC TEST: Verify German Housing Data Analytics Core Workflow

This script tests:
1. PostgreSQL connection
2. Data availability 
3. Analytics queries
4. Power BI export file existence

Author: Soso Parajanashvili
"""
import asyncio
from sqlalchemy import text
import sys
import os
sys.path.append('/app/backend')

from database import engine, ASYNC_DATABASE_URL

async def test_poc():
    print("\n" + "#"*80)
    print("# GERMAN HOUSING ANALYTICS - POC VERIFICATION")
    print("# Author: Soso Parajanashvili") 
    print("#"*80)
    
    all_tests_passed = True
    
    # TEST 1: Database Connection
    print("\n" + "="*80)
    print("TEST 1: PostgreSQL Connection")
    print("="*80)
    try:
        async with engine.connect() as conn:
            result = await conn.execute(text("SELECT version()"))
            version = result.scalar()
            print(f"✅ Connected to PostgreSQL")
            print(f"   Version: {version[:50]}...")
    except Exception as e:
        print(f"❌ Connection failed: {e}")
        all_tests_passed = False
        return
    
    # TEST 2: Data Loaded
    print("\n" + "="*80)
    print("TEST 2: Data Availability")
    print("="*80)
    try:
        async with engine.connect() as conn:
            result = await conn.execute(text("SELECT COUNT(*) FROM listings"))
            count = result.scalar()
            print(f"✅ Total listings in database: {count:,}")
            
            if count < 200000:
                print(f"⚠️  Warning: Expected ~268,000 listings, found {count:,}")
                all_tests_passed = False
    except Exception as e:
        print(f"❌ Data check failed: {e}")
        all_tests_passed = False
        return
    
    # TEST 3: Berlin Data
    print("\n" + "="*80)
    print("TEST 3: Berlin Focus Data")
    print("="*80)
    try:
        async with engine.connect() as conn:
            result = await conn.execute(text("""
                SELECT COUNT(*), 
                       ROUND(AVG(base_rent)::numeric, 2) as avg_rent,
                       ROUND(AVG(living_area)::numeric, 2) as avg_area,
                       ROUND(AVG(price_per_sqm)::numeric, 2) as avg_price_sqm
                FROM listings 
                WHERE city = 'Berlin'
            """))
            row = result.first()
            print(f"✅ Berlin listings: {row[0]:,}")
            print(f"   Average rent: €{row[1]}")
            print(f"   Average area: {row[2]} m²")
            print(f"   Average price/m²: €{row[3]}")
            
            if row[0] < 5000:
                print(f"⚠️  Warning: Expected ~10,000 Berlin listings")
                all_tests_passed = False
    except Exception as e:
        print(f"❌ Berlin data test failed: {e}")
        all_tests_passed = False
    
    # TEST 4: City Comparison
    print("\n" + "="*80)
    print("TEST 4: Top 10 Cities Analytics")
    print("="*80)
    try:
        async with engine.connect() as conn:
            result = await conn.execute(text("""
                SELECT city, 
                       COUNT(*) as listings,
                       ROUND(AVG(base_rent)::numeric, 2) as avg_rent,
                       ROUND(AVG(price_per_sqm)::numeric, 2) as price_sqm
                FROM listings
                GROUP BY city
                ORDER BY listings DESC
                LIMIT 10
            """))
            
            print(f"{'City':<20} {'Listings':<12} {'Avg Rent (€)':<15} {'Price/m² (€)'}")
            print("-"*80)
            for row in result:
                print(f"{row[0]:<20} {row[1]:<12,} {row[2]:<15} {row[3]}")
            print("✅ City comparison queries working")
    except Exception as e:
        print(f"❌ City comparison test failed: {e}")
        all_tests_passed = False
    
    # TEST 5: Complex Analytics
    print("\n" + "="*80)
    print("TEST 5: Advanced Analytics Queries")
    print("="*80)
    try:
        async with engine.connect() as conn:
            # Test: Property type distribution
            result = await conn.execute(text("""
                SELECT property_type, COUNT(*) as count
                FROM listings
                WHERE property_type IS NOT NULL
                GROUP BY property_type
                ORDER BY count DESC
                LIMIT 5
            """))
            print("✅ Property type distribution:")
            for row in result:
                print(f"   {row[0]}: {row[1]:,} listings")
            
            # Test: Amenities stats
            result = await conn.execute(text("""
                SELECT 
                    SUM(CASE WHEN has_balcony THEN 1 ELSE 0 END) as with_balcony,
                    SUM(CASE WHEN has_kitchen THEN 1 ELSE 0 END) as with_kitchen,
                    SUM(CASE WHEN has_elevator THEN 1 ELSE 0 END) as with_elevator,
                    COUNT(*) as total
                FROM listings
            """))
            row = result.first()
            print(f"\n✅ Amenities statistics:")
            print(f"   With balcony: {row[0]:,} ({row[0]/row[3]*100:.1f}%)")
            print(f"   With kitchen: {row[1]:,} ({row[1]/row[3]*100:.1f}%)")
            print(f"   With elevator: {row[2]:,} ({row[2]/row[3]*100:.1f}%)")
    except Exception as e:
        print(f"❌ Advanced analytics test failed: {e}")
        all_tests_passed = False
    
    # TEST 6: Power BI Export
    print("\n" + "="*80)
    print("TEST 6: Power BI Export File")
    print("="*80)
    powerbi_file = '/app/exports/german_housing_powerbi.csv'
    if os.path.exists(powerbi_file):
        file_size = os.path.getsize(powerbi_file)
        file_size_mb = file_size / (1024 * 1024)
        print(f"✅ Power BI CSV export exists")
        print(f"   File: {powerbi_file}")
        print(f"   Size: {file_size_mb:.2f} MB")
        
        # Count lines
        with open(powerbi_file, 'r') as f:
            line_count = sum(1 for _ in f)
        print(f"   Rows: {line_count-1:,} (excluding header)")
    else:
        print(f"❌ Power BI export not found")
        all_tests_passed = False
    
    # TEST 7: Documentation
    print("\n" + "="*80)
    print("TEST 7: Documentation Files")
    print("="*80)
    docs = [
        '/app/docs/POWERBI_SETUP_GUIDE.md',
        '/app/data/cleaned_housing_data.csv'
    ]
    for doc in docs:
        if os.path.exists(doc):
            print(f"✅ {doc}")
        else:
            print(f"⚠️  Missing: {doc}")
    
    # FINAL RESULT
    print("\n" + "="*80)
    if all_tests_passed:
        print("🎉 ALL POC TESTS PASSED!")
        print("="*80)
        print("\n✅ Core Workflow Verified:")
        print("   1. Kaggle dataset downloaded and cleaned ✓")
        print("   2. Data loaded into PostgreSQL ✓")
        print("   3. Analytics queries working ✓")
        print("   4. Power BI export generated ✓")
        print("\n🚀 Ready to build the full application!")
    else:
        print("❌ SOME TESTS FAILED")
        print("="*80)
        print("Please review the errors above before proceeding.")
    print("="*80)

async def main():
    try:
        await test_poc()
    except Exception as e:
        print(f"\n💥 POC Test Error: {e}")
        import traceback
        traceback.print_exc()
    finally:
        await engine.dispose()

if __name__ == "__main__":
    asyncio.run(main())
