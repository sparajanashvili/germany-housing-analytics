# 🎯 Key Performance Indicators (KPIs)

**Project:** German Housing Market Analytics  
**Author:** Soso Parajanashvili  
**Purpose:** Define, measure, and track critical business metrics

---

## 1. Primary KPIs (Business-Critical)

### KPI 1.1: Average Price per Square Meter (€/m²)

**Definition:**
```sql
SELECT ROUND(AVG(base_rent / living_area), 2) as avg_price_per_sqm
FROM listings
WHERE living_area > 0;
```

**Current Value:** €8.75/m² (2018-2020 average)  
**Target:** N/A (market benchmark)  
**Frequency:** Monthly updates

**Why It Matters:**
- **Standardized comparison** across different property sizes
- **Market positioning** - enables city-to-city comparison
- **Investment decisions** - ROI calculation base metric
- **Pricing strategy** - identifies overpriced/underpriced markets

**Business Impact:**
- Real estate investors use this for valuation
- Property developers for feasibility studies
- Tenants for affordability assessment

**Interpretation:**
- > €15/m²: Premium market (Munich, Frankfurt, Berlin)
- €8-15/m²: Mid-tier market
- < €8/m²: Budget/value market (Eastern cities)

---

### KPI 1.2: Year-over-Year Growth Rate (%)

**Definition:**
```sql
WITH yearly AS (
    SELECT 
        EXTRACT(YEAR FROM listing_date) as year,
        AVG(base_rent) as avg_rent
    FROM listings
    GROUP BY year
)
SELECT 
    year,
    ROUND(
        ((avg_rent - LAG(avg_rent) OVER (ORDER BY year)) 
         / LAG(avg_rent) OVER (ORDER BY year) * 100),
        2
    ) as yoy_growth_pct
FROM yearly;
```

**Current Value:** 
- 2018 → 2019: -0.1% (stable)
- 2019 → 2020: +1.3% (slight growth)

**Target:** Industry benchmark: 2-3% annual growth  
**Frequency:** Quarterly tracking

**Why It Matters:**
- **Market health indicator** - shows demand trends
- **Investment timing** - identifies market peaks/troughs
- **Regulatory impact** - tracks effect of rent control policies
- **Economic correlation** - links to GDP and employment

**Business Impact:**
- **Investors:** High growth = capital appreciation opportunity
- **Policy makers:** Monitor affordability crisis
- **Developers:** Demand forecasting for new projects

**Red Flags:**
- Growth > 5%: Bubble risk, regulatory intervention likely
- Growth < 0%: Market cooling, oversupply risk

---

### KPI 1.3: Market Concentration (Herfindahl Index)

**Definition:**
```sql
SELECT 
    SUM(POWER((COUNT(*) * 100.0 / SUM(COUNT(*)) OVER()), 2)) as herfindahl_index
FROM listings
GROUP BY city;
```

**Current Value:** ~450 (moderately fragmented)  
**Industry Benchmark:**
- < 1000: Competitive market
- 1000-1800: Moderate concentration  
- > 2500: Highly concentrated (monopoly risk)

**Frequency:** Annual review

**Why It Matters:**
- **Competition analysis** - market entry barriers
- **Pricing power** - supplier/buyer dynamics
- **Risk assessment** - single-city dependency

**Business Impact:**
- Low concentration = healthy competition, good for consumers
- High concentration = pricing power for landlords

---

## 2. Secondary KPIs (Operational Metrics)

### KPI 2.1: Median Rent (Affordability Metric)

**Definition:**
```sql
SELECT 
    PERCENTILE_CONT(0.5) WITHIN GROUP (ORDER BY base_rent) as median_rent
FROM listings;
```

**Current Value:** €490 (national median)  
**Berlin:** €970

**Why It Matters:**
- **Less affected by outliers** than average
- **Affordability benchmark** - 50% of market below this price
- **Policy setting** - used for rent control caps

**Rule of Thumb:** Rent should not exceed 30% of monthly income (German standard)

---

### KPI 2.2: Listing Volume Trend

**Definition:**
```sql
SELECT 
    EXTRACT(YEAR FROM listing_date) as year,
    COUNT(*) as total_listings
FROM listings
GROUP BY year
ORDER BY year;
```

**Current Trend:**
- 2018: 46,778 listings
- 2019: 142,541 listings (+205% - **PEAK**)
- 2020: 79,176 listings (-44% - market cooling)

**Why It Matters:**
- **Supply indicator** - high volume = oversupply risk
- **Market sentiment** - increasing listings = seller's market
- **Economic health** - correlates with construction activity

**Interpretation:**
- 2019 peak suggests market overheating
- 2020 decline indicates correction/COVID impact

---

### KPI 2.3: Price Volatility (Standard Deviation)

**Definition:**
```sql
SELECT 
    city,
    ROUND(STDDEV(price_per_sqm), 2) as price_volatility,
    ROUND(AVG(price_per_sqm) / STDDEV(price_per_sqm), 2) as coefficient_of_variation
FROM listings
GROUP BY city;
```

**Why It Matters:**
- **Risk metric** - high volatility = unpredictable market
- **Data quality** - extreme volatility may indicate errors
- **Investment risk** - stable markets preferred for long-term holding

**Business Impact:**
- Low volatility cities: Safe, predictable returns
- High volatility cities: Higher risk, potential higher returns

---

## 3. Strategic KPIs (Long-term Planning)

### KPI 3.1: Affordability Index

**Definition:**
```
Affordability Index = (Median Household Income × 0.30) / Median Rent
```

**Interpretation:**
- Index > 1.0: Affordable (rent is less than 30% of income)
- Index = 1.0: Threshold (rent exactly 30% of income)
- Index < 1.0: Unaffordable (rent burden too high)

**Why It Matters:**
- **Social policy** - identifies affordability crisis
- **Market sustainability** - unaffordable markets face correction
- **Demographic trends** - affects population migration

**Data Limitation:**
- Requires external income data (not in current dataset)
- Would need to join with Destatis (Federal Statistical Office) data

---

### KPI 3.2: Amenity Premium (%)

**Definition:**
```sql
WITH base AS (
    SELECT AVG(price_per_sqm) as base_price
    FROM listings 
    WHERE NOT has_balcony AND NOT has_kitchen AND NOT has_elevator
),
premium AS (
    SELECT AVG(price_per_sqm) as premium_price
    FROM listings
    WHERE has_balcony AND has_kitchen AND has_elevator
)
SELECT 
    ROUND(((p.premium_price - b.base_price) / b.base_price * 100), 2) as amenity_premium_pct
FROM base b, premium p;
```

**Why It Matters:**
- **ROI on improvements** - quantifies value of renovations
- **Pricing strategy** - how to position premium properties
- **Development decisions** - which amenities to include

---

## 4. KPI Dashboard Recommendations

### Executive Dashboard (C-Level)
**Refresh:** Weekly  
**Metrics:**
1. Market overview (avg price/m², YoY growth)
2. Top 5 markets by volume
3. Revenue opportunity (high-growth cities)

### Operational Dashboard (Analysts)
**Refresh:** Daily  
**Metrics:**
1. Listing volume trends
2. Price anomalies (outlier detection)
3. City rankings (competitive positioning)

### Investment Dashboard (Portfol managers)
**Refresh:** Monthly  
**Metrics:**
1. Risk-return matrix (city-level)
2. Market concentration
3. Growth forecasts

---

## 5. KPI Tracking Framework

### Data Pipeline:
```
1. Source Data → PostgreSQL (daily batch)
2. Transform → Calculate KPIs (SQL queries)
3. Store → KPI history table (time-series)
4. Visualize → Power BI / Dashboard (auto-refresh)
5. Alert → Threshold breaches (email notifications)
```

### Sample KPI Tracking Table:
```sql
CREATE TABLE kpi_history (
    id SERIAL PRIMARY KEY,
    kpi_name VARCHAR(100),
    kpi_value NUMERIC,
    measurement_date DATE,
    city VARCHAR(100),
    notes TEXT
);

-- Insert daily KPI
INSERT INTO kpi_history (kpi_name, kpi_value, measurement_date)
VALUES ('avg_price_sqm_national', 8.75, CURRENT_DATE);
```

---

## 6. KPI Actionability Matrix

| KPI | Target | Current | Status | Action Required |
|-----|--------|---------|--------|-----------------|
| Avg Price/m² | €9.00 | €8.75 | 🟡 On Track | Monitor |
| YoY Growth | 2-3% | 1.3% | 🟡 Healthy | None |
| Listing Volume | Stable | -44% (2020) | 🔴 Alert | Investigate cause |
| Price Volatility | < 3.0 | 2.8 | 🟢 Good | Maintain |
| Market Concentration | < 1000 | 450 | 🟢 Excellent | None |

---

## 7. KPI Limitations & Caveats

### Data Quality Issues:
1. **Missing values:** Some listings lack complete amenity data
2. **Temporal coverage:** Only 2018-2020 (limited trend analysis)
3. **Selection bias:** Online listings may not represent entire market

### Statistical Considerations:
1. **Outliers:** Extreme values can skew averages (use median)
2. **Seasonality:** Monthly variations not fully captured
3. **Geographic bias:** Rural areas underrepresented

### Business Context:
1. **Regulatory changes:** Rent control laws affect comparability
2. **Economic shocks:** COVID-19 impact on 2020 data
3. **Market segmentation:** Luxury vs. budget markets behave differently

---

## 8. Recommended KPI Extensions

### Short-term (Next 3 months):
1. Add **city-level KPIs** (not just national)
2. Create **real-time alerts** for threshold breaches
3. Implement **KPI dashboards** in Power BI

### Long-term (Next 6-12 months):
1. Incorporate **income data** for affordability index
2. Add **vacancy rates** (requires new data source)
3. Develop **predictive KPIs** (forecasted growth)
4. Include **competitor benchmarks** (other platforms)

---

**Summary:** These KPIs transform raw data into actionable business insights. Each metric is designed to support specific decisions: pricing strategy, investment allocation, risk management, or market positioning.

**Author:** Soso Parajanashvili  
**Last Updated:** 2024  
**Version:** 1.0
