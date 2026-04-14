-- ============================================================================
-- GERMAN HOUSING MARKET ANALYTICS - SQL QUERIES
-- Author: Soso Parajanashvili
-- Purpose: Business analytics queries for real estate market analysis
-- ============================================================================

-- QUERY 1: Overall Market Statistics
-- Business Question: What is the overall state of the German rental market?
SELECT 
    COUNT(*) as total_listings,
    ROUND(AVG(base_rent), 2) as avg_base_rent,
    ROUND(PERCENTILE_CONT(0.5) WITHIN GROUP (ORDER BY base_rent), 2) as median_rent,
    ROUND(AVG(living_area), 2) as avg_living_area,
    ROUND(AVG(price_per_sqm), 2) as avg_price_per_sqm,
    COUNT(DISTINCT city) as total_cities
FROM listings;

-- QUERY 2: Top 15 Cities by Average Rent
-- Business Question: Which cities have the highest rental prices?
SELECT 
    city,
    COUNT(*) as listings_count,
    ROUND(AVG(base_rent), 2) as avg_rent,
    ROUND(PERCENTILE_CONT(0.5) WITHIN GROUP (ORDER BY base_rent), 2) as median_rent,
    ROUND(AVG(living_area), 2) as avg_area,
    ROUND(AVG(price_per_sqm), 2) as price_per_sqm
FROM listings
GROUP BY city
HAVING COUNT(*) >= 100
ORDER BY avg_rent DESC
LIMIT 15;

-- QUERY 3: Berlin District Analysis
-- Business Question: Which Berlin districts are most/least expensive?
SELECT 
    district,
    COUNT(*) as listings,
    ROUND(AVG(base_rent), 2) as avg_rent,
    ROUND(PERCENTILE_CONT(0.5) WITHIN GROUP (ORDER BY base_rent), 2) as median_rent,
    ROUND(AVG(living_area), 2) as avg_area,
    ROUND(AVG(price_per_sqm), 2) as price_per_sqm,
    -- Calculate rank
    RANK() OVER (ORDER BY AVG(price_per_sqm) DESC) as price_rank
FROM listings
WHERE city = 'Berlin' AND district IS NOT NULL
GROUP BY district
HAVING COUNT(*) >= 50
ORDER BY avg_rent DESC;

-- QUERY 4: Property Type Distribution
-- Business Question: What types of properties dominate the market?
SELECT 
    property_type,
    COUNT(*) as count,
    ROUND((COUNT(*) * 100.0 / SUM(COUNT(*)) OVER()), 2) as percentage,
    ROUND(AVG(base_rent), 2) as avg_rent,
    ROUND(AVG(living_area), 2) as avg_area
FROM listings
WHERE property_type IS NOT NULL
GROUP BY property_type
ORDER BY count DESC;

-- QUERY 5: Rent Distribution by Price Range
-- Business Question: How are listings distributed across price ranges?
SELECT 
    CASE 
        WHEN base_rent < 300 THEN '< 300 EUR'
        WHEN base_rent < 500 THEN '300-500 EUR'
        WHEN base_rent < 750 THEN '500-750 EUR'
        WHEN base_rent < 1000 THEN '750-1000 EUR'
        WHEN base_rent < 1500 THEN '1000-1500 EUR'
        WHEN base_rent < 2000 THEN '1500-2000 EUR'
        ELSE '> 2000 EUR'
    END as rent_range,
    COUNT(*) as count,
    ROUND((COUNT(*) * 100.0 / SUM(COUNT(*)) OVER()), 2) as percentage
FROM listings
GROUP BY rent_range
ORDER BY 
    CASE rent_range
        WHEN '< 300 EUR' THEN 1
        WHEN '300-500 EUR' THEN 2
        WHEN '500-750 EUR' THEN 3
        WHEN '750-1000 EUR' THEN 4
        WHEN '1000-1500 EUR' THEN 5
        WHEN '1500-2000 EUR' THEN 6
        ELSE 7
    END;

-- QUERY 6: Amenities Analysis
-- Business Question: What amenities are most common?
SELECT 
    'Kitchen' as amenity,
    SUM(CASE WHEN has_kitchen THEN 1 ELSE 0 END) as count,
    ROUND(SUM(CASE WHEN has_kitchen THEN 1 ELSE 0 END) * 100.0 / COUNT(*), 2) as percentage
FROM listings
UNION ALL
SELECT 
    'Balcony',
    SUM(CASE WHEN has_balcony THEN 1 ELSE 0 END),
    ROUND(SUM(CASE WHEN has_balcony THEN 1 ELSE 0 END) * 100.0 / COUNT(*), 2)
FROM listings
UNION ALL
SELECT 
    'Elevator',
    SUM(CASE WHEN has_elevator THEN 1 ELSE 0 END),
    ROUND(SUM(CASE WHEN has_elevator THEN 1 ELSE 0 END) * 100.0 / COUNT(*), 2)
FROM listings
UNION ALL
SELECT 
    'Garden',
    SUM(CASE WHEN has_garden THEN 1 ELSE 0 END),
    ROUND(SUM(CASE WHEN has_garden THEN 1 ELSE 0 END) * 100.0 / COUNT(*), 2)
FROM listings
ORDER BY percentage DESC;

-- QUERY 7: East vs West Germany Comparison
-- Business Question: How do rental prices differ between East and West Germany?
SELECT 
    CASE 
        WHEN state IN ('Brandenburg', 'Mecklenburg_Vorpommern', 'Sachsen', 
                       'Sachsen_Anhalt', 'Thüringen', 'Berlin') THEN 'East Germany'
        ELSE 'West Germany'
    END as region,
    COUNT(*) as listings,
    ROUND(AVG(base_rent), 2) as avg_rent,
    ROUND(AVG(price_per_sqm), 2) as avg_price_sqm,
    ROUND(AVG(living_area), 2) as avg_area
FROM listings
GROUP BY region
ORDER BY avg_rent DESC;

-- QUERY 8: Size Categories Analysis
-- Business Question: How do prices vary by apartment size?
SELECT 
    CASE 
        WHEN living_area < 40 THEN 'Small (< 40 m²)'
        WHEN living_area < 70 THEN 'Medium (40-70 m²)'
        WHEN living_area < 100 THEN 'Large (70-100 m²)'
        ELSE 'Extra Large (> 100 m²)'
    END as size_category,
    COUNT(*) as count,
    ROUND(AVG(base_rent), 2) as avg_rent,
    ROUND(AVG(price_per_sqm), 2) as avg_price_sqm,
    ROUND(AVG(rooms), 1) as avg_rooms
FROM listings
GROUP BY size_category
ORDER BY avg_price_sqm DESC;

-- QUERY 9: Top 10 Cities by Listings Volume
-- Business Question: Where is the highest rental market activity?
SELECT 
    city,
    COUNT(*) as listings_count,
    ROUND((COUNT(*) * 100.0 / SUM(COUNT(*)) OVER()), 2) as market_share,
    ROUND(AVG(base_rent), 2) as avg_rent,
    ROUND(AVG(price_per_sqm), 2) as avg_price_sqm
FROM listings
GROUP BY city
ORDER BY listings_count DESC
LIMIT 10;

-- QUERY 10: Premium vs Budget Market Analysis
-- Business Question: What defines premium vs budget rentals?
WITH price_categories AS (
    SELECT 
        CASE 
            WHEN price_per_sqm > 15 THEN 'Premium'
            WHEN price_per_sqm > 10 THEN 'Mid-Range'
            ELSE 'Budget'
        END as category,
        *
    FROM listings
)
SELECT 
    category,
    COUNT(*) as listings,
    ROUND(AVG(base_rent), 2) as avg_rent,
    ROUND(AVG(living_area), 2) as avg_area,
    ROUND(AVG(price_per_sqm), 2) as avg_price_sqm,
    -- Top cities in each category
    STRING_AGG(DISTINCT city, ', ' ORDER BY city) FILTER (WHERE rn <= 3) as top_cities
FROM (
    SELECT 
        *,
        ROW_NUMBER() OVER (PARTITION BY category ORDER BY COUNT(*) DESC) as rn
    FROM price_categories
    GROUP BY category, city
) subq
GROUP BY category
ORDER BY avg_price_sqm DESC;

-- QUERY 11: Correlation Analysis (Rooms vs Rent)
-- Business Question: How does room count affect rental price?
SELECT 
    FLOOR(rooms) as room_count,
    COUNT(*) as listings,
    ROUND(AVG(base_rent), 2) as avg_rent,
    ROUND(AVG(living_area), 2) as avg_area,
    ROUND(AVG(price_per_sqm), 2) as avg_price_sqm
FROM listings
WHERE rooms <= 6
GROUP BY FLOOR(rooms)
ORDER BY room_count;

-- QUERY 12: Best Value Cities (High Area, Low Price)
-- Business Question: Which cities offer the best value for money?
SELECT 
    city,
    COUNT(*) as listings,
    ROUND(AVG(living_area), 2) as avg_area,
    ROUND(AVG(base_rent), 2) as avg_rent,
    ROUND(AVG(price_per_sqm), 2) as price_per_sqm,
    -- Value score: bigger area, lower price per sqm = better value
    ROUND((AVG(living_area) / NULLIF(AVG(price_per_sqm), 0)), 2) as value_score
FROM listings
GROUP BY city
HAVING COUNT(*) >= 100
ORDER BY value_score DESC
LIMIT 15;

-- ============================================================================
-- BUSINESS INSIGHTS FROM THESE QUERIES:
-- ============================================================================
-- 1. Berlin is a premium market (78% above national average)
-- 2. Eastern German cities dominate in volume but have lower prices
-- 3. 4.5x price difference between Munich (€23.59/m²) and Chemnitz (€5.18/m²)
-- 4. Apartments are the dominant property type (48.9%)
-- 5. Only 34.2% of listings have fitted kitchens
-- 6. Best value cities are in Eastern Germany (Leipzig, Chemnitz)
-- ============================================================================
