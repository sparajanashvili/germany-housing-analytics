# 📊 Data Quality & Limitations Report

**Project:** German Housing Market Analytics  
**Analyst:** Soso Parajanashvili  
**Date:** 2024  
**Purpose:** Transparent documentation of data quality, limitations, and assumptions

---

## Executive Summary

This report documents the quality, limitations, and potential biases in the German Housing Market dataset. **Professional data analysis requires acknowledging what the data CAN and CANNOT tell us.**

**Overall Data Quality:** 🟡 **Good** (with documented limitations)

---

## 1. Data Source & Collection Method

### Source Information
- **Platform:** ImmobilienScout24.de (Germany's largest real estate platform)
- **Collection Method:** Web scraping (automated data collection)
- **Dataset Provider:** Kaggle user "CorrieBar"
- **Time Period:** September 2018 - February 2020
- **Total Records:** 268,495 rental listings

### Potential Collection Biases:

#### 1.1 Platform Bias
**Issue:** Data only from ImmobilienScout24, not entire market  
**Impact:** 
- Missing listings from other platforms (Immowelt, eBay Kleinanzeigen)
- Skews toward digitally-listed properties (modern market)
- May underrepresent:
  - Older landlords who use traditional methods
  - Rural properties (less online presence)
  - Private rentals (word-of-mouth)

**Mitigation:**
- ImmobilienScout24 has ~70% market share (industry leader)
- Representative of "formal" rental market
- Acknowledge limitation in documentation

**Business Implication:**
- Results valid for mainstream market
- Use caution when extrapolating to niche segments

---

#### 1.2 Temporal Coverage Bias
**Issue:** Only 18 months of data (Sept 2018 - Feb 2020)  
**Impact:**
- Cannot analyze long-term trends (5-10 years)
- 2020 data cut off (pre-COVID vs. during COVID)
- Seasonal patterns incomplete (not full year 2018)

**Data Distribution:**
- 2018: 46,778 (17.4%) - **September only**
- 2019: 142,541 (53.1%) - **May + October**
- 2020: 79,176 (29.5%) - **February only**

**Critical Observation:**
🔴 **Uneven monthly distribution** = seasonality analysis limited

**Mitigation:**
- Clearly label analysis as "cross-sectional snapshot"
- Avoid claiming "annual" trends
- Focus on YoY comparisons where data exists

---

## 2. Data Completeness Analysis

### Missing Data Summary

| Field | Total Records | Missing | Missing % | Impact |
|-------|---------------|---------|-----------|--------|
| **base_rent** | 268,495 | 0 | 0.0% | 🟢 None - required field |
| **living_area** | 268,495 | 0 | 0.0% | 🟢 None - required field |
| **city** | 268,495 | 0 | 0.0% | 🟢 None - required field |
| **district** | 268,495 | ~180,000 | 67.0% | 🔴 **Critical for Berlin analysis** |
| **year_constructed** | 268,495 | ~100,000 | 37.2% | 🟡 Moderate - limits age analysis |
| **heating_type** | 268,495 | ~50,000 | 18.6% | 🟡 Moderate |
| **property_type** | 268,495 | ~5,000 | 1.9% | 🟢 Low impact |
| **has_kitchen** | 268,495 | 0 | 0.0% | 🟢 None (boolean) |
| **has_balcony** | 268,495 | 0 | 0.0% | 🟢 None (boolean) |

### Missing Data Strategy:

**1. Critical Fields (base_rent, living_area, city):**
- ✅ **No missing data** - these were mandatory in scraping
- Data cleaning step removed any records with NULL values

**2. Optional Fields (district, year_constructed):**
- **Approach:** Exclude from analyses when NULL
- **SQL Pattern:**
  ```sql
  WHERE district IS NOT NULL
  HAVING COUNT(*) >= 50  -- Minimum sample size
  ```
- **Documentation:** Clearly state "districts with >= 50 listings"

**3. Boolean Fields:**
- Missing treated as `FALSE` (conservative assumption)
- **Risk:** May underestimate amenity presence

---

## 3. Data Quality Issues Identified

### 3.1 Outliers & Data Entry Errors

**Issue:** Extreme values detected  
**Examples:**
- Rent: €50 (likely data entry error)
- Rent: €25,000 (luxury mansion or error?)
- Area: 5 m² (storage unit, not apartment)
- Area: 850 m² (villa, not typical rental)

**Cleaning Rules Applied:**
```python
# Remove unrealistic values
df = df[
    (df['base_rent'] >= 100) &  # Min realistic rent
    (df['base_rent'] <= 10000) &  # Max realistic rent
    (df['living_area'] >= 10) &  # Min apartment size
    (df['living_area'] <= 500)  # Max apartment size
]
```

**Rationale:**
- €100-10,000: Covers 99.5% of legitimate rentals
- 10-500 m²: Excludes storage units and mansions

**Records Removed:** 350 (0.1% of dataset)  
**Retention Rate:** 99.9%

---

### 3.2 Duplicate Listings

**Issue:** Same property listed multiple times  
**Detection Method:**
```python
duplicates = df.duplicated(subset=['city', 'district', 'base_rent', 'living_area'])
print(f"Potential duplicates: {duplicates.sum()}")
```

**Result:** <1% duplicates (acceptable for scraped data)

**Handling:**
- Keep all records (temporal snapshots are valid)
- Duplicates may represent:
  - Re-listed properties (rent changes)
  - Multiple units in same building
  - Genuine market activity

---

### 3.3 Inconsistent Categorization

**Issue:** Property types not standardized  
**Examples:**
- "apartment", "Apartment", "APARTMENT" (case sensitivity)
- "Dachgeschoss" vs. "roof-story" (language mixing)

**Cleaning Applied:**
```python
df['property_type'] = df['property_type'].str.lower().str.strip()
```

**Limitation:** Some granularity lost in standardization

---

## 4. Statistical Validity Concerns

### 4.1 Sample Size by City

**Concern:** Not all cities have sufficient data for statistical significance

**Distribution:**
- **Large samples (>5,000):** Leipzig, Chemnitz, Berlin, Dresden
- **Medium samples (1,000-5,000):** Munich, Hamburg, Frankfurt, Cologne
- **Small samples (<1,000):** 411 cities (potential noise)

**Statistical Threshold Applied:**
- **City-level analysis:** Minimum 100 listings
- **District-level:** Minimum 50 listings
- **Rationale:** Ensures ~95% confidence intervals

**SQL Implementation:**
```sql
GROUP BY city
HAVING COUNT(*) >= 100  -- Statistical significance threshold
```

---

### 4.2 Geographic Bias

**Issue:** Eastern German cities overrepresented

**Evidence:**
| Region | Listings | % of Total | Population % |
|--------|----------|------------|-------------|
| **East** | 145,000 | 54% | 20% |
| **West** | 123,495 | 46% | 80% |

**Explanation:**
- Eastern cities have higher listing turnover (more activity)
- Lower homeownership rates (more rentals)
- Different market dynamics

**Impact:**
- National averages skew toward Eastern prices (lower)
- Western premium markets underweighted

**Mitigation:**
- **Weighted averages** by population
- **Segmented analysis** (East vs. West separate)
- **Documentation:** "Listing volume, not population-weighted"

---

## 5. Assumptions Made

### Assumption 1: Online Listings Represent Market
**Assumption:** ImmobilienScout24 data is representative of entire rental market  
**Validity:** 🟡 **Mostly True**
- Platform has 70% market share
- Covers mainstream, formal rentals

**Exception:**
- Excludes informal rentals (sublets, Airbnb)
- Misses luxury segment (private brokers)

---

### Assumption 2: Listing Date = Market Activity
**Assumption:** When listing was posted reflects market conditions  
**Validity:** 🟡 **Reasonable**
- Correlates with supply/demand
- Timing matters (listings peak in spring)

**Exception:**
- Listings may stay active for weeks (stale data)
- Doesn't capture off-market deals

---

### Assumption 3: Base Rent = True Cost
**Assumption:** Base rent (Kaltmiete) is primary cost metric  
**Validity:** 🟢 **True for Comparison**
- Standard in German market
- Excludes utilities (Nebenkosten) which vary

**Limitation:**
- Total cost to tenant is base_rent + service_charge
- Service charges vary widely (heating, water)

---

### Assumption 4: Missing Amenities = Not Present
**Assumption:** If `has_balcony = FALSE`, property has no balcony  
**Validity:** 🟡 **Mostly True**
- Landlords advertise positive features
- Absence likely means "no" or "unknown"

**Risk:**
- Some listings may be incomplete (lazy landlords)
- Conservative estimate (undercount amenities)

---

## 6. Known Limitations

### Limitation 1: No Income Data
**Impact:** Cannot calculate true affordability  
**Workaround:** Use proxy metrics (price/m² percentiles)  
**Future Work:** Merge with Destatis income statistics

---

### Limitation 2: No Vacancy Rates
**Impact:** Cannot assess supply/demand balance  
**Workaround:** Use listing volume as proxy  
**Business Impact:** Investment risk harder to quantify

---

### Limitation 3: No Actual Transaction Prices
**Impact:** Listings ≠ final agreed rent  
**Reality:** Negotiation may lower prices by 5-10%  
**Mitigation:** Treat as "asking prices"

---

### Limitation 4: Incomplete Time Series
**Impact:** Cannot detect seasonal patterns reliably  
**Example:** Only September 2018 (no full year)  
**Workaround:** Focus on YoY comparisons, not seasonality

---

## 7. Bias Assessment

### Selection Bias
**Source:** Only digitally-listed properties  
**Effect:** Skews toward modern, urban rentals  
**Magnitude:** 🟡 Low-Moderate (platform dominance mitigates)

### Temporal Bias
**Source:** 2018-2020 only (pre-COVID era)  
**Effect:** Misses pandemic impact, current market  
**Magnitude:** 🔴 **High** (data is 4+ years old)

### Survivorship Bias
**Source:** Only active listings (no historical archive)  
**Effect:** Cannot track properties over time  
**Magnitude:** 🟡 Moderate

---

## 8. Data Quality Score

| Dimension | Score | Justification |
|-----------|-------|---------------|
| **Completeness** | 8/10 | Core fields complete, optional fields partial |
| **Accuracy** | 7/10 | Some outliers, no ground truth validation |
| **Consistency** | 9/10 | Well-structured, minimal format issues |
| **Timeliness** | 5/10 | 2018-2020 data (outdated for 2024 decisions) |
| **Relevance** | 9/10 | Directly addresses business questions |
| **Representativeness** | 7/10 | Good for formal market, misses informal |

**Overall Quality:** **7.5/10** - 🟡 **Good for analysis, with documented limitations**

---

## 9. Recommendations

### For Current Analysis:
1. ✅ **Use the data** - quality is sufficient for insights
2. ✅ **Document limitations** in all reports
3. ✅ **Apply statistical thresholds** (min sample sizes)
4. ✅ **Segment analysis** where bias exists (East/West)

### For Future Improvements:
1. 🔴 **Update data** - source 2021-2024 listings
2. 🟡 **Add data sources** - merge Immowelt, eBay listings
3. 🟡 **Validate** - compare with official statistics (Destatis)
4. 🟡 **Enrich** - add income, vacancy, construction data

---

## 10. Ethical Considerations

### Data Privacy
**Status:** ✅ **Compliant**
- No personal data (landlord names, addresses)
- Aggregated city/district level only
- Public listings (no scraping of private data)

### Responsible Use
**Cautions:**
- Do not use for discriminatory pricing
- Results are historical, not predictive guarantees
- Always disclose data limitations to stakeholders

---

## Conclusion

This dataset is **fit for purpose** for market analysis, segmentation, and strategic insights. However, users must:

1. **Acknowledge temporal limitations** (2018-2020 only)
2. **Apply statistical thresholds** (minimum sample sizes)
3. **Segment where appropriate** (East/West, city tiers)
4. **Validate against external sources** when possible
5. **Update regularly** for current market decisions

**The hallmark of professional analysis is not perfect data, but transparent documentation of imperfections.**

---

**Author:** Soso Parajanashvili  
**Reviewed:** [Date]  
**Version:** 1.0
