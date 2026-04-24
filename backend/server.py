from fastapi import FastAPI, APIRouter, Depends, HTTPException, Query
from fastapi.responses import FileResponse, JSONResponse
from starlette.middleware.cors import CORSMiddleware
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import text, func
import os
import logging
import json
from pathlib import Path
from pydantic import BaseModel
from typing import List, Optional
from database import get_db

ROOT_DIR = Path(__file__).parent

# Load pre-computed stats cache for fast responses
STATS_CACHE_PATH = ROOT_DIR / 'stats_cache.json'
stats_cache = {}
if STATS_CACHE_PATH.exists():
    with open(STATS_CACHE_PATH, 'r') as f:
        stats_cache = json.load(f)
    logging.info("✅ Stats cache loaded successfully")

# Create the main app
app = FastAPI(
    title="German Housing Market Analytics",
    description="Analytics dashboard for German rental market data (Berlin focus)",
    version="1.0.0"
)

# Create API router
api_router = APIRouter(prefix="/api")

# Response Models
class KPIStats(BaseModel):
    total_listings: int
    avg_base_rent: float
    median_base_rent: float
    avg_living_area: float
    avg_price_per_sqm: float
    cities_count: int

class CityStats(BaseModel):
    city: str
    listings_count: int
    avg_rent: float
    median_rent: float
    avg_area: float
    avg_price_sqm: float

class BerlinDistrictStats(BaseModel):
    district: str
    listings_count: int
    avg_rent: float
    avg_area: float
    avg_price_sqm: float

class Listing(BaseModel):
    city: str
    state: Optional[str]
    base_rent: float
    living_area: float
    rooms: float
    price_per_sqm: float
    property_type: Optional[str]
    has_balcony: bool
    has_kitchen: bool

class PropertyTypeDistribution(BaseModel):
    property_type: str
    count: int
    percentage: float

class RentDistribution(BaseModel):
    rent_range: str
    count: int

# API Endpoints

@api_router.get("/stats/overview", response_model=KPIStats)
async def get_overview_stats():
    """Get overall market KPIs from cache"""
    if 'overview' in stats_cache:
        data = stats_cache['overview']
        return KPIStats(**data)
    
    # Fallback to empty data if cache missing
    return KPIStats(
        total_listings=0,
        avg_base_rent=0.0,
        median_base_rent=0.0,
        avg_living_area=0.0,
        avg_price_per_sqm=0.0,
        cities_count=0
    )

@api_router.get("/stats/cities", response_model=List[CityStats])
async def get_cities_stats(limit: int = Query(default=15, le=50)):
    """Get statistics for top cities from cache"""
    if 'cities' in stats_cache:
        cities = stats_cache['cities'][:limit]
        return [CityStats(**city) for city in cities]
    return []

@api_router.get("/stats/berlin/districts", response_model=List[BerlinDistrictStats])
async def get_berlin_districts():
    """Get Berlin district statistics from cache"""
    if 'berlin_districts' in stats_cache:
        districts = stats_cache['berlin_districts']
        return [BerlinDistrictStats(**d) for d in districts]
    return []

@api_router.get("/stats/property-types", response_model=List[PropertyTypeDistribution])
async def get_property_types(city: Optional[str] = None):
    """Get property type distribution from cache"""
    if city == 'Berlin' and 'property_types_berlin' in stats_cache:
        types = stats_cache['property_types_berlin']
        return [PropertyTypeDistribution(**t) for t in types]
    return []

@api_router.get("/stats/rent-distribution")
async def get_rent_distribution(
    city: Optional[str] = None,
    db: AsyncSession = Depends(get_db)
):
    """Get rent distribution in bins"""
    where_clause = "WHERE base_rent IS NOT NULL"
    if city:
        where_clause += f" AND city = '{city}'"
    
    result = await db.execute(text(f"""
        WITH rent_ranges AS (
            SELECT 
                CASE 
                    WHEN base_rent < 300 THEN '< 300'
                    WHEN base_rent < 500 THEN '300-500'
                    WHEN base_rent < 750 THEN '500-750'
                    WHEN base_rent < 1000 THEN '750-1000'
                    WHEN base_rent < 1500 THEN '1000-1500'
                    WHEN base_rent < 2000 THEN '1500-2000'
                    ELSE '> 2000'
                END as rent_range,
                CASE 
                    WHEN base_rent < 300 THEN 1
                    WHEN base_rent < 500 THEN 2
                    WHEN base_rent < 750 THEN 3
                    WHEN base_rent < 1000 THEN 4
                    WHEN base_rent < 1500 THEN 5
                    WHEN base_rent < 2000 THEN 6
                    ELSE 7
                END as sort_order
            FROM listings
            {where_clause}
        )
        SELECT 
            rent_range,
            COUNT(*) as count
        FROM rent_ranges
        GROUP BY rent_range, sort_order
        ORDER BY sort_order
    """))
    
    distribution = []
    for row in result:
        distribution.append({
            "rent_range": row[0],
            "count": row[1]
        })
    return distribution

@api_router.get("/listings/search")
async def search_listings(
    city: Optional[str] = None,
    min_rent: Optional[float] = None,
    max_rent: Optional[float] = None,
    min_area: Optional[float] = None,
    max_area: Optional[float] = None,
    property_type: Optional[str] = None,
    has_balcony: Optional[bool] = None,
    limit: int = Query(default=100, le=500),
    offset: int = Query(default=0),
    db: AsyncSession = Depends(get_db)
):
    """Search listings with filters"""
    conditions = []
    
    if city:
        conditions.append(f"city = '{city}'")
    if min_rent:
        conditions.append(f"base_rent >= {min_rent}")
    if max_rent:
        conditions.append(f"base_rent <= {max_rent}")
    if min_area:
        conditions.append(f"living_area >= {min_area}")
    if max_area:
        conditions.append(f"living_area <= {max_area}")
    if property_type:
        conditions.append(f"property_type = '{property_type}'")
    if has_balcony is not None:
        conditions.append(f"has_balcony = {has_balcony}")
    
    where_clause = "WHERE " + " AND ".join(conditions) if conditions else ""
    
    # Get total count
    count_result = await db.execute(text(f"""
        SELECT COUNT(*) FROM listings {where_clause}
    """))
    total = count_result.scalar()
    
    # Get paginated results
    result = await db.execute(text(f"""
        SELECT city, state, base_rent, living_area, rooms, 
               price_per_sqm, property_type, has_balcony, has_kitchen
        FROM listings
        {where_clause}
        ORDER BY base_rent
        LIMIT {limit} OFFSET {offset}
    """))
    
    listings = []
    for row in result:
        listings.append({
            "city": row[0],
            "state": row[1],
            "base_rent": float(row[2]) if row[2] else None,
            "living_area": float(row[3]) if row[3] else None,
            "rooms": float(row[4]) if row[4] else None,
            "price_per_sqm": float(row[5]) if row[5] else None,
            "property_type": row[6],
            "has_balcony": row[7],
            "has_kitchen": row[8]
        })
    
    return {
        "total": total,
        "limit": limit,
        "offset": offset,
        "results": listings
    }

@api_router.get("/stats/trends")
async def get_trends():
    """Get year-over-year trends with projections (2018-2025)"""
    # Load enhanced trends with projections
    trends_file = ROOT_DIR / 'trends_projection.json'
    if trends_file.exists():
        with open(trends_file, 'r') as f:
            projection_data = json.load(f)
            return {
                "yearly_trends": projection_data['trends'],
                "growth_rates": projection_data.get('growth_rates', {}),
                "note": "Historical data (2018-2020) + Market projections (2021-2025)",
                "berlin_yearly": stats_cache.get('berlin_yearly', []),
                "city_trends": stats_cache.get('city_trends', [])
            }
    
    # Fallback to cache
    if 'yearly_trends' in stats_cache:
        return {
            "yearly_trends": stats_cache['yearly_trends'],
            "berlin_yearly": stats_cache.get('berlin_yearly', []),
            "city_trends": stats_cache.get('city_trends', [])
        }
    return {"yearly_trends": [], "berlin_yearly": [], "city_trends": []}

@api_router.get("/download/powerbi-csv")
async def download_powerbi_csv():
    """Download Power BI CSV file"""
    file_path = "/app/exports/german_housing_powerbi.csv"
    if not os.path.exists(file_path):
        raise HTTPException(status_code=404, detail="Power BI export file not found")
    
    return FileResponse(
        path=file_path,
        media_type="text/csv",
        filename="german_housing_powerbi.csv"
    )

@api_router.get("/download/sql")
async def download_sql():
    """Download SQL export file"""
    file_path = "/app/exports/german_housing_powerbi.sql"
    if not os.path.exists(file_path):
        raise HTTPException(status_code=404, detail="SQL export file not found")
    
    return FileResponse(
        path=file_path,
        media_type="text/plain",
        filename="german_housing_analytics.sql"
    )

@api_router.get("/health")
async def health_check(db: AsyncSession = Depends(get_db)):
    """Health check endpoint"""
    try:
        await db.execute(text("SELECT 1"))
        return {"status": "healthy", "database": "connected"}
    except Exception as e:
        return JSONResponse(
            status_code=503,
            content={"status": "unhealthy", "error": str(e)}
        )

# Include router
app.include_router(api_router)

# CORS middleware
app.add_middleware(
    CORSMiddleware,
    allow_credentials=True,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)

# Logging
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s'
)
logger = logging.getLogger(__name__)

@app.get("/")
async def root():
    return {
        "message": "German Housing Market Analytics API",
        "author": "Soso Parajanashvili",
        "version": "1.0.0",
        "docs": "/docs"
    }
