-- ============================================================================
-- ADVANCED SQL ANALYTICS - GERMAN HOUSING MARKET
-- Author: Soso Parajanashvili
-- Purpose: Production-grade business analytics queries
-- Database: PostgreSQL 13+
-- ============================================================================

-- ============================================================================
-- QUERY 1: TOP 5 MOST EXPENSIVE DISTRICTS (BERLIN) - WINDOW FUNCTIONS
-- Business Question: Which Berlin districts command premium prices?
-- ============================================================================
WITH district_metrics AS (
    SELECT 
        district,
        COUNT(*) as total_listings,
        ROUND(AVG(base_rent), 2) as avg_rent,
        ROUND(AVG(price_per_sqm), 2) as avg_price_sqm,
        ROUND(PERCENTILE_CONT(0.5) WITHIN GROUP (ORDER BY price_per_sqm), 2) as median_price_sqm,
        ROUND(STDDEV(price_per_sqm), 2) as price_volatility
    FROM listings
    WHERE city = 'Berlin' 
      AND district IS NOT NULL
      AND price_per_sqm IS NOT NULL
    GROUP BY district
    HAVING COUNT(*) >= 50  -- Statistical significance
),
ranked_districts AS (
    SELECT 
        district,
        total_listings,
        avg_rent,
        avg_price_sqm,
        median_price_sqm,
        price_volatility,
        RANK() OVER (ORDER BY avg_price_sqm DESC) as price_rank,
        ROUND(
            (avg_price_sqm - AVG(avg_price_sqm) OVER()) / STDDEV(avg_price_sqm) OVER(),
            2
        ) as price_zscore  -- Standard deviations from mean
    FROM district_metrics
)
SELECT 
    price_rank,
    district,
    total_listings,
    avg_rent,
    avg_price_sqm,
    median_price_sqm,
    price_volatility,
    CASE 
        WHEN price_zscore > 1.5 THEN 'Ultra Premium'
        WHEN price_zscore > 0.5 THEN 'Premium'
        WHEN price_zscore > -0.5 THEN 'Mid-Market'
        ELSE 'Value'
    END as market_segment
FROM ranked_districts
WHERE price_rank <= 5
ORDER BY price_rank;

-- Business Insight: Identifies premium districts for investor targeting
-- KPI Impact: Defines market segmentation strategy


-- ============================================================================
-- QUERY 2: YEAR-OVER-YEAR GROWTH RATES - LAG FUNCTIONS
-- Business Question: Which cities show strongest rent growth?
-- ============================================================================
WITH yearly_averages AS (
    SELECT 
        EXTRACT(YEAR FROM listing_date) as year,
        city,
        COUNT(*) as listings,
        ROUND(AVG(base_rent), 2) as avg_rent,
        ROUND(AVG(price_per_sqm), 2) as avg_price_sqm
    FROM listings
    WHERE listing_date IS NOT NULL
    GROUP BY year, city
    HAVING COUNT(*) >= 100  -- Minimum sample size
),
growth_analysis AS (
    SELECT 
        year,
        city,
        listings,
        avg_rent,
        avg_price_sqm,
        LAG(avg_rent) OVER (PARTITION BY city ORDER BY year) as prev_year_rent,
        LAG(avg_price_sqm) OVER (PARTITION BY city ORDER BY year) as prev_year_price_sqm
    FROM yearly_averages
)
SELECT 
    city,
    year,
    avg_rent,
    prev_year_rent,
    ROUND(
        ((avg_rent - prev_year_rent) / NULLIF(prev_year_rent, 0) * 100),
        2
    ) as yoy_growth_pct,
    avg_price_sqm,
    ROUND(
        ((avg_price_sqm - prev_year_price_sqm) / NULLIF(prev_year_price_sqm, 0) * 100),
        2
    ) as price_sqm_yoy_growth_pct,
    CASE 
        WHEN ((avg_rent - prev_year_rent) / NULLIF(prev_year_rent, 0) * 100) > 5 THEN 'High Growth'
        WHEN ((avg_rent - prev_year_rent) / NULLIF(prev_year_rent, 0) * 100) > 2 THEN 'Moderate Growth'
        WHEN ((avg_rent - prev_year_rent) / NULLIF(prev_year_rent, 0) * 100) > 0 THEN 'Low Growth'
        ELSE 'Declining'
    END as growth_category
FROM growth_analysis
WHERE prev_year_rent IS NOT NULL
ORDER BY yoy_growth_pct DESC NULLS LAST
LIMIT 20;

-- Business Insight: Identifies high-growth markets for investment prioritization
-- Decision Support: Portfolio allocation strategy


-- ============================================================================
-- QUERY 3: MARKET SHARE ANALYSIS - CUMULATIVE DISTRIBUTION
-- Business Question: What % of market do top cities represent?
-- ============================================================================
WITH city_volumes AS (
    SELECT 
        city,
        COUNT(*) as listings,
        ROUND(AVG(base_rent), 2) as avg_rent
    FROM listings
    GROUP BY city
),
ranked_cities AS (
    SELECT 
        city,
        listings,
        avg_rent,
        ROW_NUMBER() OVER (ORDER BY listings DESC) as city_rank,
        ROUND(
            (listings::numeric / SUM(listings) OVER()) * 100,
            2
        ) as market_share_pct,
        ROUND(
            SUM(listings) OVER (ORDER BY listings DESC ROWS BETWEEN UNBOUNDED PRECEDING AND CURRENT ROW)::numeric 
            / SUM(listings) OVER() * 100,
            2
        ) as cumulative_market_share
    FROM city_volumes
)
SELECT 
    city_rank,
    city,
    listings,
    market_share_pct,
    cumulative_market_share,
    CASE 
        WHEN cumulative_market_share <= 50 THEN 'Top 50% Coverage'
        WHEN cumulative_market_share <= 80 THEN 'Next 30%'
        ELSE 'Long Tail'
    END as portfolio_priority
FROM ranked_cities
WHERE city_rank <= 20
ORDER BY city_rank;

-- Business Insight: 80/20 rule - top cities for market coverage
-- Strategic Value: Resource allocation for sales/marketing


-- ============================================================================
-- QUERY 4: PRICE ANOMALY DETECTION - STATISTICAL OUTLIERS
-- Business Question: Which listings are mispriced (opportunity/fraud)?
-- ============================================================================
WITH city_benchmarks AS (
    SELECT 
        city,
        AVG(price_per_sqm) as avg_price_sqm,
        STDDEV(price_per_sqm) as stddev_price_sqm,
        PERCENTILE_CONT(0.25) WITHIN GROUP (ORDER BY price_per_sqm) as q1,
        PERCENTILE_CONT(0.75) WITHIN GROUP (ORDER BY price_per_sqm) as q3
    FROM listings
    WHERE price_per_sqm IS NOT NULL
    GROUP BY city
),
anomalies AS (
    SELECT 
        l.city,
        l.district,
        l.base_rent,
        l.living_area,
        l.price_per_sqm,
        b.avg_price_sqm,
        b.stddev_price_sqm,
        ROUND(
            (l.price_per_sqm - b.avg_price_sqm) / NULLIF(b.stddev_price_sqm, 0),
            2
        ) as z_score,
        b.q1,
        b.q3,
        (b.q3 - b.q1) * 1.5 as iqr_threshold
    FROM listings l
    JOIN city_benchmarks b ON l.city = b.city
    WHERE l.price_per_sqm IS NOT NULL
)
SELECT 
    city,
    district,
    base_rent,
    living_area,
    price_per_sqm,
    avg_price_sqm as city_avg,
    z_score,
    CASE 
        WHEN z_score > 3 THEN 'Extreme Overpriced'
        WHEN z_score > 2 THEN 'Overpriced'
        WHEN z_score < -3 THEN 'Extreme Underpriced (Opportunity?)'
        WHEN z_score < -2 THEN 'Underpriced (Opportunity?)'
        ELSE 'Normal'
    END as pricing_category,
    CASE 
        WHEN price_per_sqm > (q3 + iqr_threshold) THEN 'Upper Outlier'
        WHEN price_per_sqm < (q1 - iqr_threshold) THEN 'Lower Outlier'
        ELSE 'Within Range'
    END as iqr_status
FROM anomalies
WHERE ABS(z_score) > 2  -- 2+ standard deviations
ORDER BY z_score DESC
LIMIT 50;

-- Business Insight: Fraud detection, pricing errors, investment opportunities
-- Risk Management: Data quality monitoring


-- ============================================================================
-- QUERY 5: COHORT ANALYSIS - LISTING MONTH PERFORMANCE
-- Business Question: Do listings posted in certain months perform better?
-- ============================================================================
WITH monthly_cohorts AS (
    SELECT 
        TO_CHAR(listing_date, 'YYYY-MM') as cohort_month,
        EXTRACT(MONTH FROM listing_date) as month_number,
        COUNT(*) as listings,
        ROUND(AVG(base_rent), 2) as avg_rent,
        ROUND(AVG(price_per_sqm), 2) as avg_price_sqm,
        ROUND(AVG(living_area), 2) as avg_area
    FROM listings
    WHERE listing_date IS NOT NULL
    GROUP BY cohort_month, month_number
),
month_ranks AS (
    SELECT 
        cohort_month,
        month_number,
        TO_CHAR(TO_DATE(month_number::text, 'MM'), 'Month') as month_name,
        listings,
        avg_rent,
        avg_price_sqm,
        RANK() OVER (ORDER BY avg_price_sqm DESC) as price_rank,
        ROUND(
            AVG(avg_price_sqm) OVER (PARTITION BY month_number),
            2
        ) as month_avg_price
    FROM monthly_cohorts
)
SELECT 
    month_name,
    COUNT(*) as years_analyzed,
    ROUND(AVG(avg_price_sqm), 2) as avg_monthly_price_sqm,
    ROUND(MIN(avg_price_sqm), 2) as min_price,
    ROUND(MAX(avg_price_sqm), 2) as max_price,
    ROUND(STDDEV(avg_price_sqm), 2) as price_volatility,
    CASE 
        WHEN AVG(avg_price_sqm) > 9 THEN 'High Season'
        WHEN AVG(avg_price_sqm) > 8.5 THEN 'Mid Season'
        ELSE 'Low Season'
    END as seasonality
FROM month_ranks
GROUP BY month_name, month_number
ORDER BY month_number;

-- Business Insight: Seasonal pricing patterns for timing strategy
-- Marketing Value: When to launch campaigns


-- ============================================================================
-- QUERY 6: COMPETITIVE POSITIONING - PERCENTILE RANKING
-- Business Question: Where does each city rank in affordability?
-- ============================================================================
WITH city_stats AS (
    SELECT 
        city,
        COUNT(*) as listings,
        ROUND(AVG(base_rent), 2) as avg_rent,
        ROUND(AVG(price_per_sqm), 2) as avg_price_sqm,
        ROUND(AVG(living_area), 2) as avg_area
    FROM listings
    GROUP BY city
    HAVING COUNT(*) >= 100
),
percentile_ranks AS (
    SELECT 
        city,
        listings,
        avg_rent,
        avg_price_sqm,
        avg_area,
        PERCENT_RANK() OVER (ORDER BY avg_price_sqm) as price_percentile,
        NTILE(4) OVER (ORDER BY avg_price_sqm) as price_quartile,
        NTILE(10) OVER (ORDER BY avg_price_sqm) as price_decile
    FROM city_stats
)
SELECT 
    city,
    listings,
    avg_rent,
    avg_price_sqm,
    ROUND(price_percentile * 100, 1) as affordability_score,  -- 0 = most affordable, 100 = most expensive
    price_quartile,
    CASE price_quartile
        WHEN 1 THEN 'Budget Friendly'
        WHEN 2 THEN 'Affordable'
        WHEN 3 THEN 'Mid-Premium'
        WHEN 4 THEN 'Premium'
    END as market_tier,
    price_decile
FROM percentile_ranks
ORDER BY avg_price_sqm DESC;

-- Business Insight: Competitive positioning for pricing strategy
-- Customer Segmentation: Target audience by affordability


-- ============================================================================
-- QUERY 7: PROPERTY FEATURES VALUE ANALYSIS - AMENITY PREMIUM
-- Business Question: How much do amenities increase rent?
-- ============================================================================
WITH feature_impact AS (
    SELECT 
        city,
        has_balcony,
        has_kitchen,
        has_elevator,
        COUNT(*) as listings,
        ROUND(AVG(price_per_sqm), 2) as avg_price_sqm
    FROM listings
    WHERE city IN ('Berlin', 'München', 'Hamburg', 'Frankfurt', 'Köln')
    GROUP BY city, has_balcony, has_kitchen, has_elevator
    HAVING COUNT(*) >= 20
),
base_prices AS (
    SELECT 
        city,
        AVG(avg_price_sqm) FILTER (WHERE NOT has_balcony AND NOT has_kitchen AND NOT has_elevator) as base_price
    FROM feature_impact
    GROUP BY city
)
SELECT 
    f.city,
    f.has_balcony,
    f.has_kitchen,
    f.has_elevator,
    f.listings,
    f.avg_price_sqm,
    b.base_price,
    ROUND(f.avg_price_sqm - b.base_price, 2) as price_premium,
    ROUND(
        ((f.avg_price_sqm - b.base_price) / NULLIF(b.base_price, 0) * 100),
        1
    ) as premium_pct
FROM feature_impact f
JOIN base_prices b ON f.city = b.city
WHERE (f.has_balcony OR f.has_kitchen OR f.has_elevator)
ORDER BY f.city, premium_pct DESC;

-- Business Insight: ROI on property improvements
-- Investment Decision: Which amenities add most value


-- ============================================================================
-- QUERY 8: MARKET CONCENTRATION - HERFINDAHL INDEX
-- Business Question: Is the market concentrated in few cities?
-- ============================================================================
WITH market_shares AS (
    SELECT 
        city,
        COUNT(*) as listings,
        POWER(
            (COUNT(*)::numeric / SUM(COUNT(*)) OVER()) * 100,
            2
        ) as squared_market_share
    FROM listings
    GROUP BY city
),
concentration_metric AS (
    SELECT 
        SUM(squared_market_share) as herfindahl_index,
        COUNT(*) as total_cities,
        CASE 
            WHEN SUM(squared_market_share) > 2500 THEN 'Highly Concentrated'
            WHEN SUM(squared_market_share) > 1500 THEN 'Moderately Concentrated'
            ELSE 'Fragmented'
        END as market_structure
    FROM market_shares
)
SELECT 
    m.city,
    m.listings,
    ROUND(
        (m.listings::numeric / SUM(m.listings) OVER()) * 100,
        2
    ) as market_share_pct,
    c.herfindahl_index,
    c.market_structure,
    RANK() OVER (ORDER BY m.listings DESC) as city_rank
FROM market_shares m
CROSS JOIN concentration_metric c
ORDER BY m.listings DESC
LIMIT 15;

-- Business Insight: Market competition intensity
-- Strategic Planning: Market entry barriers assessment


-- ============================================================================
-- QUERY 9: PORTFOLIO OPTIMIZATION - RISK-RETURN MATRIX
-- Business Question: Which cities offer best risk-adjusted returns?
-- ============================================================================
WITH city_risk_return AS (
    SELECT 
        city,
        COUNT(*) as listings,
        ROUND(AVG(price_per_sqm), 2) as avg_price_sqm,
        ROUND(STDDEV(price_per_sqm), 2) as price_volatility,
        ROUND(
            AVG(price_per_sqm) / NULLIF(STDDEV(price_per_sqm), 0),
            2
        ) as sharpe_ratio  -- Return per unit of risk
    FROM listings
    WHERE price_per_sqm IS NOT NULL
    GROUP BY city
    HAVING COUNT(*) >= 100 AND STDDEV(price_per_sqm) > 0
),
quartiles AS (
    SELECT 
        PERCENTILE_CONT(0.5) WITHIN GROUP (ORDER BY avg_price_sqm) as median_return,
        PERCENTILE_CONT(0.5) WITHIN GROUP (ORDER BY price_volatility) as median_risk
    FROM city_risk_return
)
SELECT 
    c.city,
    c.listings,
    c.avg_price_sqm as expected_return,
    c.price_volatility as risk,
    c.sharpe_ratio,
    CASE 
        WHEN c.avg_price_sqm > q.median_return AND c.price_volatility < q.median_risk THEN 'High Return, Low Risk ⭐'
        WHEN c.avg_price_sqm > q.median_return AND c.price_volatility > q.median_risk THEN 'High Return, High Risk'
        WHEN c.avg_price_sqm < q.median_return AND c.price_volatility < q.median_risk THEN 'Low Return, Low Risk'
        ELSE 'Low Return, High Risk ⚠️'
    END as investment_category
FROM city_risk_return c
CROSS JOIN quartiles q
ORDER BY c.sharpe_ratio DESC NULLS LAST
LIMIT 20;

-- Business Insight: Portfolio diversification strategy
-- Investment Grade: Risk-adjusted city rankings


-- ============================================================================
-- QUERY 10: CUSTOMER SEGMENTATION - RFM-STYLE ANALYSIS
-- Business Question: Segment properties for targeted marketing
-- ============================================================================
WITH property_segments AS (
    SELECT 
        city,
        district,
        base_rent,
        living_area,
        price_per_sqm,
        rooms,
        NTILE(3) OVER (ORDER BY price_per_sqm) as price_tier,
        NTILE(3) OVER (ORDER BY living_area DESC) as size_tier,
        CASE 
            WHEN has_balcony AND has_kitchen AND has_elevator THEN 3
            WHEN (has_balcony::int + has_kitchen::int + has_elevator::int) >= 2 THEN 2
            ELSE 1
        END as amenity_tier
    FROM listings
    WHERE city = 'Berlin'
      AND base_rent IS NOT NULL
      AND living_area IS NOT NULL
)
SELECT 
    CASE price_tier
        WHEN 1 THEN 'Budget'
        WHEN 2 THEN 'Mid-Range'
        WHEN 3 THEN 'Luxury'
    END as price_segment,
    CASE size_tier
        WHEN 1 THEN 'Compact'
        WHEN 2 THEN 'Standard'
        WHEN 3 THEN 'Spacious'
    END as size_segment,
    CASE amenity_tier
        WHEN 1 THEN 'Basic'
        WHEN 2 THEN 'Enhanced'
        WHEN 3 THEN 'Premium'
    END as amenity_level,
    COUNT(*) as properties,
    ROUND(AVG(base_rent), 2) as avg_rent,
    ROUND(AVG(price_per_sqm), 2) as avg_price_sqm,
    -- Marketing persona
    CASE 
        WHEN price_tier = 1 AND size_tier = 3 THEN 'Value Seekers (Big Space, Low Price)'
        WHEN price_tier = 3 AND amenity_tier = 3 THEN 'Luxury Segment'
        WHEN price_tier = 2 AND size_tier = 2 THEN 'Mass Market'
        WHEN price_tier = 1 AND size_tier = 1 THEN 'Students/Singles'
        ELSE 'Mixed Segment'
    END as target_persona
FROM property_segments
GROUP BY price_tier, size_tier, amenity_tier
HAVING COUNT(*) >= 10
ORDER BY properties DESC;

-- Business Insight: Targeted marketing campaigns by segment
-- Sales Strategy: Persona-based approach

-- ============================================================================
-- END OF ADVANCED SQL QUERIES
-- Total Queries: 10 advanced business analytics queries
-- Techniques Used: Window functions, CTEs, LAG/LEAD, RANK/NTILE, statistical functions
-- Business Value: Investment decisions, pricing strategy, market segmentation
-- ============================================================================
