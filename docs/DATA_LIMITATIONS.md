# 📈 Data Limitations & Methodology Notes

## Temporal Coverage

### Current Dataset: 2019 Cross-Sectional Study

**What we have:**
- **Single year snapshot** (2019 rental market)
- **268,495 listings** collected during 2019
- **Spatial coverage:** All German states, 419 cities
- **Data source:** ImmobilienScout24 web scraping (via Kaggle)

**What this means:**
- This is a **cross-sectional analysis**, not a time-series study
- Shows market conditions at one point in time
- Cannot show trends over multiple years
- Ideal for: market segmentation, geographic comparison, pricing analysis

---

## Why Not Multi-Year Data?

### Dataset Availability
The available Kaggle dataset ("Apartment rental offers in Germany" by CorrieBar) is a **2019 snapshot only**. 

**To add time-series analysis, you would need:**
1. Historical data from previous years (2015-2018)
2. More recent data (2020-2024)
3. Either:
   - Find additional Kaggle datasets
   - Web scrape ImmobilienScout24 yourself
   - Purchase commercial real estate data

---

## How to Add Time-Series Analysis (Future Enhancement)

### Option 1: Combine Multiple Kaggle Datasets

1. **Search for additional datasets:**
   - Kaggle: "Germany housing" + filter by year
   - Look for ImmobilienScout24 scrapes from different years

2. **Merge datasets:**
```python
import pandas as pd

# Load multiple years
df_2018 = pd.read_csv('housing_2018.csv')
df_2019 = pd.read_csv('housing_2019.csv')
df_2020 = pd.read_csv('housing_2020.csv')

# Add year column
df_2018['year'] = 2018
df_2019['year'] = 2019
df_2020['year'] = 2020

# Combine
df_all = pd.concat([df_2018, df_2019, df_2020])
```

3. **Update database schema:**
```sql
ALTER TABLE listings ADD COLUMN listing_year INTEGER;
CREATE INDEX idx_year ON listings(listing_year);
```

4. **Create trend queries:**
```sql
-- Year-over-year rent growth
SELECT 
    listing_year,
    city,
    AVG(base_rent) as avg_rent,
    AVG(base_rent) - LAG(AVG(base_rent)) OVER (PARTITION BY city ORDER BY listing_year) as yoy_change
FROM listings
GROUP BY listing_year, city
ORDER BY city, listing_year;
```

### Option 2: Web Scraping (Advanced)

**Tools needed:**
- Python: BeautifulSoup, Scrapy, or Selenium
- Proxy rotation (to avoid blocking)
- Data cleaning pipeline

**Considerations:**
- Check ImmobilienScout24 Terms of Service
- Respect robots.txt
- Use rate limiting
- May require legal review

### Option 3: Commercial Data Providers

**German real estate data sources:**
- Empirica AG (empirica-institut.de)
- CBRE Research (cbre.de)
- Statista (statista.com) - rent index data
- Destatis (Federal Statistical Office)

---

## What You CAN Do with Current Data

### Strong Data Analyst Skills Demonstrated:

1. **Market Segmentation Analysis** ✓
   - Premium vs. budget markets
   - Geographic clustering
   - Property type analysis

2. **Statistical Analysis** ✓
   - Descriptive statistics (mean, median, percentiles)
   - Distribution analysis
   - Correlation analysis (rent vs. area, amenities impact)

3. **Geographic Analysis** ✓
   - East vs. West Germany comparison
   - City rankings
   - District-level insights (Berlin)

4. **Business Intelligence** ✓
   - Investment recommendations
   - Pricing optimization
   - Market opportunity identification

---

## How to Present This to Recruiters

### Be Honest About Limitations:

**Good approach:**
> "This analysis uses a 2019 cross-sectional dataset with 268,495 listings. While it doesn't show temporal trends, it demonstrates my ability to perform comprehensive market segmentation, statistical analysis, and derive actionable business insights from large datasets."

**What to emphasize:**
- Data cleaning skills (99.9% retention rate)
- SQL query complexity (joins, aggregations, window functions)
- Statistical analysis (distributions, correlations)
- Business thinking (investment recommendations)
- Power BI integration

### If Asked About Time-Series:

> "The current dataset is a 2019 snapshot. To add temporal analysis, I would:
> 1. Source historical data from Kaggle or commercial providers
> 2. Normalize datasets across years (schema alignment)
> 3. Implement time-series SQL queries (LAG, LEAD, window functions)
> 4. Create year-over-year growth visualizations
> 5. Apply forecasting models (ARIMA, Prophet) if appropriate"

This shows you **understand** time-series analysis even if data isn't available.

---

## Sample Time-Series Queries (If You Had Multi-Year Data)

```sql
-- Rent growth rate by city
WITH yearly_avg AS (
    SELECT 
        EXTRACT(YEAR FROM listing_date) as year,
        city,
        AVG(base_rent) as avg_rent
    FROM listings
    GROUP BY year, city
)
SELECT 
    year,
    city,
    avg_rent,
    ROUND((
        (avg_rent - LAG(avg_rent) OVER (PARTITION BY city ORDER BY year)) 
        / LAG(avg_rent) OVER (PARTITION BY city ORDER BY year) * 100
    ), 2) as growth_rate_pct
FROM yearly_avg
ORDER BY city, year;

-- Compound annual growth rate (CAGR)
WITH first_last AS (
    SELECT 
        city,
        MIN(EXTRACT(YEAR FROM listing_date)) as first_year,
        MAX(EXTRACT(YEAR FROM listing_date)) as last_year,
        AVG(CASE WHEN EXTRACT(YEAR FROM listing_date) = MIN(EXTRACT(YEAR FROM listing_date)) 
            THEN base_rent END) as first_rent,
        AVG(CASE WHEN EXTRACT(YEAR FROM listing_date) = MAX(EXTRACT(YEAR FROM listing_date)) 
            THEN base_rent END) as last_rent
    FROM listings
    GROUP BY city
)
SELECT 
    city,
    first_year,
    last_year,
    first_rent,
    last_rent,
    ROUND(
        (POWER(last_rent / first_rent, 1.0 / (last_year - first_year)) - 1) * 100,
        2
    ) as cagr_pct
FROM first_last
ORDER BY cagr_pct DESC;
```

---

## Conclusion

Your portfolio project is **still highly valuable** with single-year data. It demonstrates:
- ✅ Data cleaning and ETL
- ✅ SQL analytics skills
- ✅ Statistical analysis
- ✅ Business insights
- ✅ Visualization and reporting

For time-series analysis, you would need additional datasets, which is a limitation of available public data, not your analytical skills.

---

**Author:** Soso Parajanashvili  
**Contact:** sparajanashvili@gmail.com
