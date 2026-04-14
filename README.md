# 🏠 German Housing Market Analysis (Berlin Focus)

**A Professional Data Analytics Portfolio Project**

**Author:** Soso Parajanashvili  
**LinkedIn:** [linkedin.com/in/soso-parajanashvili1](https://www.linkedin.com/in/soso-parajanashvili1/)  
**GitHub:** [github.com/sparajanashvili](https://github.com/sparajanashvili)  
**Location:** Braunschweig, Germany 🇩🇪

---

## 📊 Project Overview

This is a **complete, end-to-end data analytics project** analyzing Germany's rental housing market with a special focus on Berlin. The project demonstrates real-world data analysis skills that German companies value in junior data analysts.

### 🎯 Business Problem

**Question:** *How can real estate companies, investors, and policy makers make data-driven decisions about the German rental market?*

**Why it matters:**
- Germany is facing a housing crisis, especially in major cities like Berlin, Munich, and Hamburg
- Rent prices vary dramatically between regions (Eastern vs. Western Germany)
- Real estate investors need to understand market dynamics to optimize pricing and investment strategies
- Policy makers need data to address affordable housing challenges

### 💡 Key Business Insights

1. **Berlin Premium Market**
   - Average rent: €1,151.91 (78% above national average)
   - Average price/m²: €14.37
   - 10,388 listings (3.9% of total market)
   - **Insight:** Berlin commands premium pricing but shows high demand

2. **East-West Price Divide**
   - Munich: €23.59/m² vs. Chemnitz: €5.18/m² (4.5x difference)
   - Eastern cities (Leipzig, Chemnitz, Dresden) dominate listing volume but have lower prices
   - **Insight:** Opportunity for investors in undervalued Eastern markets

3. **Market Distribution**
   - Leipzig leads with 13,719 listings (affordable mid-tier market)
   - Top 10 cities account for 28% of all listings
   - **Insight:** Market concentration in major urban centers

---

## 🛠️ Tech Stack

### Data Processing & Analysis
- **Python 3.11:** Core programming language
- **Pandas:** Data cleaning, transformation, aggregation
- **NumPy:** Numerical computations
- **Matplotlib/Seaborn:** Exploratory data analysis visualizations

### Database & Storage
- **PostgreSQL:** Relational database (hosted on Supabase)
- **SQLAlchemy:** ORM and query builder
- **Asyncpg:** Async PostgreSQL driver

### Backend API
- **FastAPI:** Modern REST API framework
- **Pydantic:** Data validation
- **Uvicorn:** ASGI server

### Frontend Dashboard
- **React 18:** UI framework
- **Recharts:** Interactive data visualizations
- **Tailwind CSS:** Styling
- **i18next:** Bilingual support (English/German)

### Business Intelligence
- **Power BI:** Data export ready for dashboards
- **CSV Export:** 268,495 listings (583 MB)

---

## 📁 Project Structure

```
german-housing-analytics/
├── data/                      # Dataset files
│   ├── cleaned/
│   │   └── cleaned_housing_data.csv
│   └── raw/
│       └── immo_data.csv
├── etl/                       # ETL pipeline
│   ├── explore_data.py       # Data exploration
│   ├── clean_transform.py    # Data cleaning
│   ├── load_to_postgres.py   # Database loading
│   └── generate_stats_cache.py
├── sql/                       # SQL queries & examples
│   └── analytics_queries.sql # Business queries
├── backend/                   # FastAPI application
│   ├── server.py             # API endpoints
│   ├── models.py             # Database models
│   └── database.py           # DB configuration
├── frontend/                  # React dashboard
│   └── src/
│       ├── pages/            # Dashboard pages
│       └── components/       # Reusable components
├── exports/                   # Power BI exports
│   ├── german_housing_powerbi.csv
│   └── german_housing_powerbi.sql
├── docs/                      # Documentation
│   ├── BUSINESS_INSIGHTS.md
│   ├── METHODOLOGY.md
│   └── POWERBI_SETUP_GUIDE.md
└── README.md                  # This file
```

---

## 🚀 Quick Start

### Prerequisites
- Python 3.11+
- PostgreSQL 13+
- Node.js 18+
- Power BI Desktop (optional)

### 1. Data Processing

```bash
# Explore the dataset
cd etl
python explore_data.py

# Clean and transform
python clean_transform.py

# Load into PostgreSQL
python load_to_postgres.py
```

### 2. Run Backend API

```bash
cd backend
pip install -r requirements.txt
uvicorn server:app --reload --host 0.0.0.0 --port 8001
```

API Documentation: http://localhost:8001/docs

### 3. Run Frontend Dashboard

```bash
cd frontend
yarn install
yarn start
```

Dashboard: http://localhost:3000

### 4. Power BI Setup

1. Download `exports/german_housing_powerbi.csv`
2. Open Power BI Desktop
3. Get Data → Text/CSV
4. Select the CSV file
5. Load and start building dashboards!

See [docs/POWERBI_SETUP_GUIDE.md](docs/POWERBI_SETUP_GUIDE.md) for detailed instructions.

---

## 📈 Key Features

### 1. Comprehensive ETL Pipeline
- **Data Cleaning:** Handled missing values, removed duplicates, filtered outliers
- **Data Transformation:** Standardized formats, computed derived fields
- **Data Quality:** 99.9% retention rate (268,495 of 268,850 original records)

### 2. Analytics API (FastAPI)
- **10+ endpoints** for different analytics needs
- **Fast response times** using pre-computed statistics
- **Documented** with OpenAPI/Swagger
- **Production-ready** with proper error handling

### 3. Interactive Dashboard
- **6 pages:** Overview, Berlin Analysis, City Comparison, Data Explorer, Downloads, Methodology
- **Bilingual:** English/German language toggle
- **Responsive:** Works on desktop and mobile
- **Professional design:** Clean, modern, LinkedIn-ready

### 4. Business Intelligence
- **Power BI ready:** CSV export optimized for import
- **SQL export:** Complete database schema for analysis
- **Data dictionary:** Field descriptions and data types

---

## 📊 Dataset Information

**Source:** ImmobilienScout24 rental listings (via Kaggle)  
**Time Period:** 2019 snapshot  
**Total Records:** 268,495 apartments  
**Geographic Coverage:** All German states  
**Key Fields:**

- **Location:** City, state, postal code, district
- **Pricing:** Base rent (Kaltmiete), total rent, service charges
- **Property:** Living area (m²), rooms, floor, type, condition
- **Amenities:** Kitchen, balcony, garden, elevator, parking
- **Computed:** Price per m², rent range categories

---

## 🔍 SQL Analysis Examples

### Top 10 Most Expensive Cities (Avg Rent)
```sql
SELECT 
    city,
    COUNT(*) as listings,
    ROUND(AVG(base_rent), 2) as avg_rent,
    ROUND(AVG(price_per_sqm), 2) as avg_price_sqm
FROM listings
GROUP BY city
HAVING COUNT(*) >= 100
ORDER BY avg_rent DESC
LIMIT 10;
```

### Berlin Districts Price Analysis
```sql
SELECT 
    district,
    COUNT(*) as listings,
    ROUND(AVG(base_rent), 2) as avg_rent,
    PERCENTILE_CONT(0.5) WITHIN GROUP (ORDER BY base_rent) as median_rent,
    ROUND(AVG(price_per_sqm), 2) as price_per_sqm
FROM listings
WHERE city = 'Berlin' AND district IS NOT NULL
GROUP BY district
HAVING COUNT(*) >= 50
ORDER BY avg_rent DESC;
```

### Property Type Distribution
```sql
SELECT 
    property_type,
    COUNT(*) as count,
    ROUND((COUNT(*) * 100.0 / SUM(COUNT(*)) OVER()), 2) as percentage
FROM listings
WHERE property_type IS NOT NULL
GROUP BY property_type
ORDER BY count DESC;
```

See [sql/analytics_queries.sql](sql/analytics_queries.sql) for more examples.

---

## 💼 Business Value

This project demonstrates:

### For Real Estate Companies
- **Market Intelligence:** Understand pricing dynamics across regions
- **Investment Strategy:** Identify undervalued markets (Eastern Germany)
- **Competitive Analysis:** Benchmark against market averages

### For Policy Makers
- **Affordability Analysis:** Identify areas with housing affordability challenges
- **Regional Disparities:** Quantify East-West price differences
- **Market Trends:** Monitor rental market evolution

### For Investors
- **ROI Optimization:** Target cities with best price/demand ratio
- **Risk Assessment:** Understand market concentration
- **Portfolio Diversification:** Geographic spread opportunities

---

## 🎓 Skills Demonstrated

✅ **Data Cleaning:** Handled missing data, outliers, inconsistencies  
✅ **ETL Pipeline:** End-to-end data processing workflow  
✅ **SQL:** Complex queries, aggregations, window functions  
✅ **Python:** Pandas, NumPy, data analysis  
✅ **Database Design:** PostgreSQL schema optimization  
✅ **API Development:** FastAPI, REST principles  
✅ **Frontend:** React, data visualization  
✅ **BI Tools:** Power BI integration  
✅ **Business Analysis:** Insights, recommendations  
✅ **Documentation:** Professional, clear, comprehensive  

---

## 📸 Screenshots

### Overview Dashboard
![Overview](docs/screenshots/overview.png)

### Berlin Analysis
![Berlin](docs/screenshots/berlin.png)

### City Comparison
![Comparison](docs/screenshots/comparison.png)

---

## 🔗 Live Demo

🌐 **Live Application:** [https://berlin-data-explorer.preview.emergentagent.com](https://berlin-data-explorer.preview.emergentagent.com)

---

## 📝 License & Attribution

**Dataset:** ImmobilienScout24 rental listings (2019) via Kaggle  
**Author:** Soso Parajanashvili  
**Purpose:** Educational and portfolio demonstration  
**License:** MIT

---

## 📬 Contact

**Soso Parajanashvili**  
📧 Email: sparajanashvili@gmail.com  
💼 LinkedIn: [linkedin.com/in/soso-parajanashvili1](https://www.linkedin.com/in/soso-parajanashvili1/)  
👨‍💻 GitHub: [github.com/sparajanashvili](https://github.com/sparajanashvili)  
📍 Location: Braunschweig, Germany

---

**Built with ❤️ for the German data analytics community**
