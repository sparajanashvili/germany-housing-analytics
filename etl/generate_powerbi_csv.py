"""Generate Power BI-ready CSV export"""
import asyncio
from sqlalchemy import text
import csv
import sys
sys.path.append('/app/backend')

from database import engine

async def generate_powerbi_csv():
    print("\n" + "="*80)
    print("GENERATING POWER BI CSV EXPORT")
    print("="*80)
    
    output_file = '/app/exports/german_housing_data.csv'
    
    async with engine.connect() as conn:
        # Get total count
        result = await conn.execute(text("SELECT COUNT(*) FROM listings"))
        total = result.scalar()
        print(f"✓ Total listings: {total:,}")
        
        # Export all data at once
        print("✓ Fetching data from database...")
        result = await conn.execute(text("""
            SELECT 
                city,
                state,
                postal_code,
                district,
                base_rent,
                total_rent,
                service_charge,
                living_area,
                rooms,
                floor,
                property_type,
                property_condition,
                year_constructed,
                heating_type,
                has_kitchen,
                has_balcony,
                has_garden,
                has_elevator,
                price_per_sqm,
                listing_date
            FROM listings
            ORDER BY city, base_rent
        """))
        
        rows = result.fetchall()
        print(f"✓ Fetched {len(rows):,} rows")
        
        # Write to CSV
        print("✓ Writing CSV file...")
        with open(output_file, 'w', newline='', encoding='utf-8') as csvfile:
            writer = csv.writer(csvfile)
            
            # Write header
            writer.writerow([
                'City', 'State', 'PostalCode', 'District',
                'BaseRent_EUR', 'TotalRent_EUR', 'ServiceCharge_EUR',
                'LivingArea_SQM', 'Rooms', 'Floor', 'PropertyType', 'Condition',
                'YearConstructed', 'HeatingType',
                'HasKitchen', 'HasBalcony', 'HasGarden', 'HasElevator',
                'PricePerSQM_EUR', 'ListingDate'
            ])
            
            # Write data
            for i, row in enumerate(rows):
                writer.writerow(row)
                if (i + 1) % 50000 == 0:
                    print(f"  Written {i+1:,} rows...")
        
        print(f"\n✓ Export complete: {len(rows):,} rows")
    
    # Get file size
    import os
    file_size = os.path.getsize(output_file)
    file_size_mb = file_size / (1024 * 1024)
    
    print(f"✓ File size: {file_size_mb:.2f} MB")
    print(f"✓ Saved to: {output_file}")
    
    print("\n" + "="*80)
    print("✅ POWER BI CSV EXPORT COMPLETE!")
    print("="*80)
    print("\nThis CSV can be directly imported into Power BI Desktop:")
    print("1. Open Power BI Desktop")
    print("2. Get Data → Text/CSV")
    print("3. Select german_housing_data.csv")
    print("4. Load and start building dashboards!")

async def main():
    try:
        await generate_powerbi_csv()
    except Exception as e:
        print(f"\n❌ ERROR: {str(e)}")
        import traceback
        traceback.print_exc()
    finally:
        await engine.dispose()

if __name__ == "__main__":
    asyncio.run(main())
