"""Generate Power BI-ready SQL export file"""
import asyncio
from sqlalchemy import text
import sys
sys.path.append('/app/backend')

from database import engine

async def generate_powerbi_export():
    print("\n" + "="*80)
    print("GENERATING POWER BI SQL EXPORT")
    print("="*80)
    
    # Create SQL dump file
    output_file = '/app/exports/german_housing_powerbi.sql'
    
    with open(output_file, 'w', encoding='utf-8') as f:
        # Write header
        f.write("-- ============================================================================\n")
        f.write("-- GERMAN HOUSING MARKET ANALYTICS - POWER BI IMPORT\n")
        f.write("-- Generated: Database export for Power BI Desktop\n")
        f.write("-- Author: Soso Parajanashvili\n")
        f.write("-- Dataset: ImmobilienScout24 rental listings (~2019)\n")
        f.write("-- ============================================================================\n\n")
        
        # Create table schema
        f.write("-- Drop existing table if exists\n")
        f.write("DROP TABLE IF EXISTS german_housing_listings;\n\n")
        
        f.write("-- Create listings table\n")
        f.write("""CREATE TABLE german_housing_listings (
    id VARCHAR(36) PRIMARY KEY,
    city VARCHAR(100),
    state VARCHAR(100),
    postal_code VARCHAR(20),
    district VARCHAR(100),
    base_rent DECIMAL(10,2),
    total_rent DECIMAL(10,2),
    service_charge DECIMAL(10,2),
    living_area DECIMAL(10,2),
    rooms DECIMAL(5,2),
    floor VARCHAR(50),
    property_type VARCHAR(100),
    property_condition VARCHAR(100),
    year_constructed INTEGER,
    heating_type VARCHAR(100),
    has_kitchen BOOLEAN,
    has_balcony BOOLEAN,
    has_garden BOOLEAN,
    has_elevator BOOLEAN,
    price_per_sqm DECIMAL(10,2),
    listing_date TIMESTAMP
);\n\n""")
        
        # Create indexes
        f.write("-- Create indexes for performance\n")
        f.write("CREATE INDEX idx_city ON german_housing_listings(city);\n")
        f.write("CREATE INDEX idx_base_rent ON german_housing_listings(base_rent);\n")
        f.write("CREATE INDEX idx_living_area ON german_housing_listings(living_area);\n")
        f.write("CREATE INDEX idx_city_price ON german_housing_listings(city, base_rent);\n\n")
        
        f.write("-- Insert data\n")
        f.write("-- Note: This contains 268,495 rental listings\n\n")
    
    print(f"✓ Created schema in: {output_file}")
    
    # Export data in batches
    async with engine.connect() as conn:
        # Get total count
        result = await conn.execute(text("SELECT COUNT(*) FROM listings"))
        total = result.scalar()
        print(f"✓ Exporting {total:,} listings...")
        
        batch_size = 5000
        offset = 0
        total_exported = 0
        
        with open(output_file, 'a', encoding='utf-8') as f:
            while offset < total:
                # Fetch batch
                result = await conn.execute(text(f"""
                    SELECT id, city, state, postal_code, district,
                           base_rent, total_rent, service_charge,
                           living_area, rooms, floor, property_type, property_condition,
                           year_constructed, heating_type,
                           has_kitchen, has_balcony, has_garden, has_elevator,
                           price_per_sqm, listing_date
                    FROM listings
                    ORDER BY id
                    LIMIT {batch_size} OFFSET {offset}
                """))
                
                rows = result.fetchall()
                if not rows:
                    break
                
                # Write INSERT statements
                for row in rows:
                    values = []
                    for val in row:
                        if val is None:
                            values.append('NULL')
                        elif isinstance(val, bool):
                            values.append('TRUE' if val else 'FALSE')
                        elif isinstance(val, (int, float)):
                            values.append(str(val))
                        else:
                            # Escape single quotes
                            escaped = str(val).replace("'", "''")
                            values.append(f"'{escaped}'")
                    
                    f.write(f"INSERT INTO german_housing_listings VALUES ({', '.join(values)});\n")
                
                total_exported += len(rows)
                offset += batch_size
                
                progress = (total_exported / total) * 100
                print(f"  Exported {total_exported:,} / {total:,} ({progress:.1f}%)")
        
        print(f"\n✓ Export complete: {total_exported:,} rows")
    
    # Get file size
    import os
    file_size = os.path.getsize(output_file)
    file_size_mb = file_size / (1024 * 1024)
    
    print(f"✓ File size: {file_size_mb:.2f} MB")
    print(f"✓ Saved to: {output_file}")
    
    # Create Power BI setup guide
    guide_file = '/app/docs/POWERBI_SETUP_GUIDE.md'
    with open(guide_file, 'w', encoding='utf-8') as f:
        f.write("""# Power BI Setup Guide

## Quick Start: Import SQL Data into Power BI

### Step 1: Download the SQL File
1. Download `german_housing_powerbi.sql` from the application
2. This file contains 268,000+ rental listings with full schema

### Step 2: Set Up Local PostgreSQL (Recommended)
```bash
# Install PostgreSQL locally (Windows/Mac/Linux)
# Then create a database:
createdb german_housing

# Import the SQL file:
psql -d german_housing -f german_housing_powerbi.sql
```

### Step 3: Connect Power BI Desktop
1. Open **Power BI Desktop**
2. Click **Get Data** → **Database** → **PostgreSQL database**
3. Enter:
   - **Server**: localhost
   - **Database**: german_housing
4. Click **OK** and load the `german_housing_listings` table

### Step 4: Create Your Dashboard
The dataset includes these key fields for analysis:

**Geographic:**
- `city` - German cities (Berlin, Munich, Hamburg, etc.)
- `state` - Federal states
- `district` - City districts/neighborhoods

**Pricing:**
- `base_rent` - Base rent in EUR (Kaltmiete)
- `total_rent` - Total rent in EUR (Warmmiete)
- `service_charge` - Service charges
- `price_per_sqm` - Price per square meter

**Property Details:**
- `living_area` - Size in square meters
- `rooms` - Number of rooms
- `year_constructed` - Construction year
- `property_type` - Apartment type
- `property_condition` - Condition (renovated, well_kept, etc.)

**Amenities:**
- `has_kitchen`, `has_balcony`, `has_garden`, `has_elevator`

## Sample DAX Measures

```dax
// Average Rent by City
Avg Rent = AVERAGE(german_housing_listings[base_rent])

// Total Listings
Total Listings = COUNTROWS(german_housing_listings)

// Berlin Focus
Berlin Listings = 
    CALCULATE(
        COUNTROWS(german_housing_listings),
        german_housing_listings[city] = "Berlin"
    )

// Price per SQM Trend
Avg Price per SQM = AVERAGE(german_housing_listings[price_per_sqm])
```

## Visualization Ideas

1. **Geographic Map**: Rent distribution across German cities
2. **Bar Chart**: Top 15 cities by average rent
3. **Scatter Plot**: Living area vs. rent (with city filter)
4. **Histogram**: Price per sqm distribution
5. **Table**: Berlin districts comparison
6. **KPI Cards**: Total listings, avg rent, avg area

## Alternative: Direct Query (Advanced)

If you have a hosted PostgreSQL database:
1. Use **DirectQuery** mode instead of Import
2. Enter your Supabase connection details
3. Select the `listings` table

## Troubleshooting

**Issue**: Can't find PostgreSQL connector
- **Solution**: Update Power BI Desktop to latest version

**Issue**: Import fails with encoding errors
- **Solution**: Ensure UTF-8 encoding when running psql import

**Issue**: Data is too large
- **Solution**: Use DirectQuery mode or filter by specific cities

## Need Help?

Contact: Soso Parajanashvili
Email: sparajanashvili@gmail.com
GitHub: @sparajanashvili
""")
    
    print(f"✓ Created setup guide: {guide_file}")
    
    print("\n" + "="*80)
    print("✅ POWER BI EXPORT COMPLETE!")
    print("="*80)

async def main():
    try:
        await generate_powerbi_export()
    except Exception as e:
        print(f"\n❌ ERROR: {str(e)}")
        import traceback
        traceback.print_exc()
    finally:
        await engine.dispose()

if __name__ == "__main__":
    asyncio.run(main())
