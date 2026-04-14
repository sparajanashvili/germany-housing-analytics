from fastapi import FastAPI, APIRouter, Depends, HTTPException, Query
from fastapi.responses import FileResponse, JSONResponse
from starlette.middleware.cors import CORSMiddleware
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import text, func
import os
import logging
from pathlib import Path
from pydantic import BaseModel
from typing import List, Optional
from database import get_db

ROOT_DIR = Path(__file__).parent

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
async def get_overview_stats(db: AsyncSession = Depends(get_db)):
    """Get overall market KPIs"""
    result = await db.execute(text("""
        SELECT 
            COUNT(*) as total,
            ROUND(AVG(base_rent)::numeric, 2) as avg_rent,
            PERCENTILE_CONT(0.5) WITHIN GROUP (ORDER BY base_rent) as median_rent,
            ROUND(AVG(living_area)::numeric, 2) as avg_area,
            ROUND(AVG(price_per_sqm)::numeric, 2) as avg_price_sqm,
            COUNT(DISTINCT city) as cities
        FROM listings
    """))
    row = result.first()
    
    return KPIStats(
        total_listings=row[0],
        avg_base_rent=float(row[1]),
        median_base_rent=float(row[2]),
        avg_living_area=float(row[3]),
        avg_price_per_sqm=float(row[4]),
        cities_count=row[5]
    )

@api_router.get("/stats/cities", response_model=List[CityStats])
async def get_cities_stats(
    limit: int = Query(default=15, le=50),
    db: AsyncSession = Depends(get_db)
):
    """Get statistics for top cities"""
    result = await db.execute(text(f"""
        SELECT 
            city,
            COUNT(*) as listings,
            ROUND(AVG(base_rent)::numeric, 2) as avg_rent,
            PERCENTILE_CONT(0.5) WITHIN GROUP (ORDER BY base_rent) as median_rent,
            ROUND(AVG(living_area)::numeric, 2) as avg_area,
            ROUND(AVG(price_per_sqm)::numeric, 2) as avg_price_sqm
        FROM listings
        GROUP BY city
        ORDER BY listings DESC
        LIMIT {limit}
    """))
    
    cities = []
    for row in result:
        cities.append(CityStats(
            city=row[0],
            listings_count=row[1],
            avg_rent=float(row[2]),
            median_rent=float(row[3]),
            avg_area=float(row[4]),
            avg_price_sqm=float(row[5])
        ))
    return cities

@api_router.get("/stats/berlin/districts", response_model=List[BerlinDistrictStats])
async def get_berlin_districts(db: AsyncSession = Depends(get_db)):
    """Get Berlin district statistics"""
    result = await db.execute(text("""
        SELECT 
            COALESCE(district, 'Unknown') as district,
            COUNT(*) as listings,
            ROUND(AVG(base_rent)::numeric, 2) as avg_rent,
            ROUND(AVG(living_area)::numeric, 2) as avg_area,
            ROUND(AVG(price_per_sqm)::numeric, 2) as avg_price_sqm
        FROM listings
        WHERE city = 'Berlin' AND district IS NOT NULL
        GROUP BY district
        HAVING COUNT(*) >= 10
        ORDER BY listings DESC
        LIMIT 20
    """))
    
    districts = []
    for row in result:
        districts.append(BerlinDistrictStats(
            district=row[0],
            listings_count=row[1],
            avg_rent=float(row[2]),
            avg_area=float(row[3]),
            avg_price_sqm=float(row[4])
        ))
    return districts

@api_router.get("/stats/property-types", response_model=List[PropertyTypeDistribution])
async def get_property_types(
    city: Optional[str] = None,
    db: AsyncSession = Depends(get_db)
):
    """Get property type distribution"""
    where_clause = "WHERE property_type IS NOT NULL"
    if city:
        where_clause += f" AND city = '{city}'"
    
    result = await db.execute(text(f"""
        WITH totals AS (
            SELECT COUNT(*) as total FROM listings {where_clause}
        )
        SELECT 
            property_type,
            COUNT(*) as count,
            ROUND((COUNT(*) * 100.0 / totals.total)::numeric, 2) as percentage
        FROM listings, totals
        {where_clause}
        GROUP BY property_type, totals.total
        ORDER BY count DESC
        LIMIT 10
    """))
    
    types = []
    for row in result:
        types.append(PropertyTypeDistribution(
            property_type=row[0],
            count=row[1],
            percentage=float(row[2])
        ))
    return types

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
            COUNT(*) as count
        FROM listings
        {where_clause}
        GROUP BY rent_range
        ORDER BY 
            CASE rent_range
                WHEN '< 300' THEN 1
                WHEN '300-500' THEN 2
                WHEN '500-750' THEN 3
                WHEN '750-1000' THEN 4
                WHEN '1000-1500' THEN 5
                WHEN '1500-2000' THEN 6
                ELSE 7
            END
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
