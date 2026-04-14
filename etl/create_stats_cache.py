"""Create aggregated stats table for fast API responses"""
import asyncio
from sqlalchemy import text
import sys
sys.path.append('/app/backend')

from database import engine

async def create_stats_cache():
    print("Creating stats cache table...")
    
    async with engine.begin() as conn:
        # Create cache table
        await conn.execute(text("""
            DROP TABLE IF EXISTS stats_cache CASCADE;
            
            CREATE TABLE stats_cache (
                id SERIAL PRIMARY KEY,
                stat_key VARCHAR(100) UNIQUE,
                stat_value TEXT,
                updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
            );
        """))
        
        # Insert overall stats
        await conn.execute(text("""
            INSERT INTO stats_cache (stat_key, stat_value)
            VALUES ('overview', (
                SELECT json_build_object(
                    'total_listings', COUNT(*),
                    'avg_base_rent', ROUND(AVG(base_rent)::numeric, 2),
                    'median_base_rent', PERCENTILE_CONT(0.5) WITHIN GROUP (ORDER BY base_rent),
                    'avg_living_area', ROUND(AVG(living_area)::numeric, 2),
                    'avg_price_per_sqm', ROUND(AVG(price_per_sqm)::numeric, 2),
                    'cities_count', COUNT(DISTINCT city)
                )::text
                FROM listings
            ));
        """))
        
        print("✓ Stats cache created successfully!")
    
    await engine.dispose()

if __name__ == "__main__":
    asyncio.run(create_stats_cache())
