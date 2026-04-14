# 🚀 GitHub Setup & Project Organization Guide

**Project:** German Housing Market Analytics  
**Author:** Soso Parajanashvili  
**GitHub:** github.com/sparajanashvili

---

## STEP 1: Download Your Project from Emergent

### Method 1: Using Emergent Download (Recommended)

1. **In Emergent Dashboard:**
   - Look for "Download Project" or "Export" button
   - Click to download entire project as ZIP
   - Extract ZIP to your computer

2. **File Location:**
   ```
   Downloads/
   └── german-housing-analytics/
       ├── backend/
       ├── frontend/
       ├── data/
       ├── docs/
       └── README.md
   ```

### Method 2: Manual Download (If needed)

Download these key folders manually:
- `/app/backend/` → `backend/`
- `/app/frontend/` → `frontend/`
- `/app/data/` → `data/`
- `/app/docs/` → `docs/`
- `/app/sql/` → `sql/`
- `/app/etl/` → `etl/`
- `/app/exports/` → `exports/`
- `/app/README.md`

---

## STEP 2: Organize Project Structure for GitHub

### Recommended GitHub Structure:

```
german-housing-analytics/
├── README.md                          # Main project description
├── .gitignore                         # Files to exclude from Git
│
├── data/                              # Dataset files
│   ├── raw/
│   │   └── immo_data.csv             # Original Kaggle data
│   └── cleaned/
│       └── cleaned_housing_data.csv   # Processed data
│
├── sql/                               # SQL queries
│   ├── analytics_queries.sql          # Basic queries
│   └── advanced_analytics_queries.sql # Advanced queries (NEW)
│
├── etl/                               # ETL pipeline scripts
│   ├── explore_data.py
│   ├── clean_transform.py
│   ├── load_to_postgres.py
│   └── generate_stats_cache.py
│
├── backend/                           # FastAPI application
│   ├── server.py
│   ├── models.py
│   ├── database.py
│   ├── requirements.txt
│   └── .env.example                   # Template (no real credentials)
│
├── frontend/                          # React dashboard
│   ├── src/
│   │   ├── pages/
│   │   ├── components/
│   │   └── i18n.js
│   ├── public/
│   ├── package.json
│   └── .env.example
│
├── exports/                           # Power BI & SQL exports
│   ├── german_housing_powerbi.csv     # For Power BI import
│   └── german_housing_powerbi.sql     # Database dump
│
├── docs/                              # Documentation
│   ├── screenshots/                   # Dashboard images
│   │   ├── overview.png
│   │   ├── trends.png
│   │   ├── berlin.png
│   │   ├── comparison.png
│   │   └── downloads.png
│   ├── BUSINESS_INSIGHTS.md           # Business analysis
│   ├── KPI_DEFINITIONS.md             # KPI documentation
│   ├── DATA_QUALITY_REPORT.md         # Data quality analysis
│   ├── METHODOLOGY.md                 # ETL process
│   ├── POWERBI_SETUP_GUIDE.md         # Power BI instructions
│   └── VERCEL_DEPLOYMENT_GUIDE.md     # Deployment guide
│
└── notebooks/                         # (Optional) Jupyter notebooks
    └── exploratory_analysis.ipynb
```

---

## STEP 3: Prepare Files for GitHub

### A. Create .gitignore File

**File:** `.gitignore`

```
# Environment variables (NEVER commit credentials)
.env
*.env
!.env.example

# Large data files (use Git LFS or exclude)
data/raw/*.csv
*.zip

# Database files
*.sqlite
*.db

# Python
__pycache__/
*.pyc
*.pyo
*.pyd
venv/
.venv/
*.egg-info/
.pytest_cache/

# Node.js
node_modules/
.npm/
build/
dist/
*.log

# IDEs
.vscode/
.idea/
*.swp
*.swo

# OS
.DS_Store
Thumbs.db

# Logs
*.log
logs/
```

### B. Create .env.example Files

**File:** `backend/.env.example`

```
# PostgreSQL Database
DATABASE_URL=postgresql://user:password@host:port/database

# CORS Settings
CORS_ORIGINS=*

# MongoDB (legacy, not used)
MONGO_URL=mongodb://localhost:27017
DB_NAME=housing_analytics
```

**File:** `frontend/.env.example`

```
# Backend API URL
REACT_APP_BACKEND_URL=http://localhost:8001
```

⚠️ **IMPORTANT:** Never commit real `.env` files with passwords!

---

## STEP 4: Add Screenshots

### How to Take Professional Screenshots:

#### Method 1: Using Browser DevTools (Best Quality)

1. **Open Dashboard:**
   - Go to: https://berlin-data-explorer.preview.emergentagent.com

2. **Take Screenshots:**
   - Windows: `Win + Shift + S`
   - Mac: `Cmd + Shift + 4`
   - Or use browser screenshot tools

3. **Resize & Optimize:**
   ```bash
   # Install ImageMagick (optional, for optimization)
   # Resize to 1200px width
   magick overview.png -resize 1200x overview_optimized.png
   ```

4. **Save to:**
   ```
   docs/screenshots/
   ├── overview.png           # Homepage with KPIs
   ├── trends.png             # Market trends page
   ├── berlin.png             # Berlin analysis
   ├── comparison.png         # City comparison
   ├── explorer.png           # Data explorer
   ├── downloads.png          # Downloads page
   └── methodology.png        # Methodology page
   ```

#### Method 2: Full Page Screenshots (Chrome)

1. Open Chrome DevTools (`F12`)
2. Press `Ctrl + Shift + P` (Windows) or `Cmd + Shift + P` (Mac)
3. Type "Capture full size screenshot"
4. Press Enter
5. Screenshot saved to Downloads

### Screenshot Naming Convention:

```
overview_dashboard.png       # Main dashboard
trends_analysis.png          # Time-series charts
berlin_districts.png         # Berlin deep-dive
city_comparison_chart.png    # Interactive comparison
data_explorer_filters.png    # Search interface
downloads_powerbi.png        # Export options
```

---

## STEP 5: Upload to GitHub

### A. Initialize Git Repository

```bash
# Navigate to your project folder
cd ~/Downloads/german-housing-analytics

# Initialize Git
git init

# Add all files
git add .

# Commit
git commit -m "Initial commit: German Housing Market Analytics Portfolio"
```

### B. Create GitHub Repository

1. **Go to GitHub:**
   - Visit: https://github.com/sparajanashvili
   - Click "New Repository" (green button)

2. **Repository Settings:**
   - **Name:** `german-housing-analytics`
   - **Description:** "Advanced data analytics project: German rental market analysis with SQL, Python, PostgreSQL, and Power BI"
   - **Visibility:** ✅ **Public** (for portfolio)
   - **Initialize:** ❌ Do NOT check "Add README" (you already have one)

3. **Click "Create Repository"**

### C. Push to GitHub

```bash
# Add GitHub remote
git remote add origin https://github.com/sparajanashvili/german-housing-analytics.git

# Rename branch to main
git branch -M main

# Push to GitHub
git push -u origin main
```

### D. Verify Upload

- Visit: https://github.com/sparajanashvili/german-housing-analytics
- You should see all files and folders
- README.md should display as homepage

---

## STEP 6: Handle Large Files (CSV Data)

### Problem: CSV files are too large for GitHub (>100MB)

#### Solution 1: Use Git LFS (Large File Storage)

```bash
# Install Git LFS
git lfs install

# Track large CSV files
git lfs track "*.csv"
git lfs track "data/raw/*.csv"
git lfs track "exports/*.csv"

# Commit .gitattributes
git add .gitattributes
git commit -m "Configure Git LFS for CSV files"

# Push
git push
```

#### Solution 2: Exclude Large Files (Recommended for Portfolio)

**Update `.gitignore`:**

```
# Exclude large data files
data/raw/immo_data.csv
exports/german_housing_powerbi.csv
```

**Instead, provide download link in README:**

```markdown
## 📊 Dataset

Due to file size (583 MB), the dataset is not included in this repository.

**Download:**
- Original dataset: [Kaggle - German Apartment Rentals](https://www.kaggle.com/datasets/corrieaar/apartment-rental-offers-in-germany)
- Power BI Export: [Google Drive Link](your-google-drive-link)
- SQL Dump: [Dropbox Link](your-dropbox-link)

**Quick Start:**
1. Download `german_housing_powerbi.csv`
2. Place in `/exports/` folder
3. Follow Power BI setup guide in `/docs/`
```

#### Solution 3: Use External Hosting

**Upload large files to:**
- **Google Drive** (free, 15GB)
- **Dropbox** (free, 2GB)
- **GitHub Releases** (up to 2GB per file)

**GitHub Releases Method (Best for Portfolio):**

1. Go to your repo → "Releases" → "Create a new release"
2. Tag: `v1.0-data`
3. Title: "Dataset Files"
4. Upload CSV files as attachments
5. Publish release
6. Link in README

---

## STEP 7: Enhance README with Screenshots

### Update README.md:

```markdown
# 🏠 German Housing Market Analytics

![Project Banner](docs/screenshots/overview_dashboard.png)

## 📊 Project Overview

[Your description...]

## 🎯 Key Features

### Interactive Dashboards

**Market Trends (2018-2020)**
![Trends Analysis](docs/screenshots/trends_analysis.png)

**Berlin Deep-Dive**
![Berlin Analysis](docs/screenshots/berlin_districts.png)

**City Comparison**
![City Comparison](docs/screenshots/city_comparison_chart.png)

## 🛠️ Tech Stack

[Your tech stack...]

## 📈 Key Insights

[Your insights...]

## 🚀 Quick Start

[Setup instructions...]
```

### Markdown Image Syntax:

```markdown
# Absolute path (from repo root)
![Alt Text](docs/screenshots/image.png)

# Relative path (from README location)
![Alt Text](./docs/screenshots/image.png)

# With caption
![Overview Dashboard](docs/screenshots/overview.png)
*Figure 1: Main dashboard showing KPIs and market trends*

# Resized image (HTML)
<img src="docs/screenshots/overview.png" alt="Dashboard" width="800"/>
```

---

## STEP 8: Download & Use Power BI Data

### A. Download from GitHub (After Upload)

#### Option 1: Download Entire Repository

```bash
# Clone repository
git clone https://github.com/sparajanashvili/german-housing-analytics.git

# Navigate to exports folder
cd german-housing-analytics/exports/

# You'll find:
# - german_housing_powerbi.csv (for Power BI)
# - german_housing_powerbi.sql (for database import)
```

#### Option 2: Download Single File

1. Go to GitHub repo
2. Navigate to: `exports/german_housing_powerbi.csv`
3. Click "Download" or "Raw" → Right-click → "Save As"

### B. Import to Power BI Desktop

#### Step-by-Step:

1. **Open Power BI Desktop**

2. **Get Data:**
   - Click "Get Data" → "Text/CSV"
   - Select `german_housing_powerbi.csv`
   - Click "Load"

3. **Verify Data:**
   - Check "Fields" panel (right side)
   - You should see:
     - `City`, `State`, `BaseRent_EUR`
     - `LivingArea_SQM`, `Rooms`
     - `PricePerSQM_EUR`, `HasBalcony`, etc.

4. **Create Visualizations:**

**Example KPI Card:**
- Drag "BaseRent_EUR" to canvas
- Change visualization to "Card"
- Add calculation: `Average Rent = AVERAGE(Data[BaseRent_EUR])`

**Example Bar Chart:**
- Drag "City" to X-axis
- Drag "BaseRent_EUR" to Y-axis (change to Average)
- Sort by value descending

### C. Import SQL Dump to PostgreSQL

```bash
# Create database
createdb german_housing

# Import SQL file
psql -d german_housing -f exports/german_housing_powerbi.sql

# Verify
psql -d german_housing -c "SELECT COUNT(*) FROM german_housing_listings;"
# Should return: 268495
```

### D. Connect Power BI to PostgreSQL (Advanced)

1. **Power BI Desktop:**
   - Get Data → Database → PostgreSQL

2. **Connection Details:**
   - **Server:** localhost (or your Supabase URL)
   - **Database:** german_housing
   - **Data Connectivity:** DirectQuery or Import

3. **Credentials:**
   - Username: your_db_user
   - Password: your_db_password

4. **Select Tables:**
   - Check `german_housing_listings`
   - Click "Load"

---

## STEP 9: Update Data (Future)

### How to Add New Data:

#### Scenario: New 2024 Data Available

**Step 1: Get New Data**
```bash
# Download new Kaggle dataset
kaggle datasets download -d [new-dataset-name]

# Extract
unzip archive.zip -d data/raw/
```

**Step 2: Run ETL Pipeline**
```bash
# Clean and transform
cd etl/
python clean_transform.py --input ../data/raw/immo_data_2024.csv

# Load to database
python load_to_postgres.py

# Regenerate cache
python generate_stats_cache.py
```

**Step 3: Regenerate Exports**
```bash
# Generate new Power BI CSV
python generate_powerbi_csv.py

# Output: exports/german_housing_powerbi_2024.csv
```

**Step 4: Update GitHub**
```bash
git add exports/german_housing_powerbi_2024.csv
git commit -m "Update: Add 2024 housing data"
git push
```

**Step 5: Refresh Power BI**
- Open Power BI Desktop
- Home → Refresh
- Or replace data source with new CSV

---

## STEP 10: GitHub Best Practices

### A. Add Topics/Tags to Repository

1. Go to your repo on GitHub
2. Click "Settings" → Scroll to "Topics"
3. Add:
   - `data-analytics`
   - `sql`
   - `python`
   - `postgresql`
   - `power-bi`
   - `fastapi`
   - `react`
   - `etl`
   - `german-housing-market`
   - `portfolio-project`

### B. Enable GitHub Pages (Optional)

**Host your React dashboard on GitHub Pages:**

1. Settings → Pages
2. Source: Deploy from branch
3. Branch: main, folder: /frontend/build
4. Your site: `https://sparajanashvili.github.io/german-housing-analytics`

### C. Add Badges to README

```markdown
![GitHub stars](https://img.shields.io/github/stars/sparajanashvili/german-housing-analytics)
![GitHub forks](https://img.shields.io/github/forks/sparajanashvili/german-housing-analytics)
![License](https://img.shields.io/badge/license-MIT-blue.svg)
![Python](https://img.shields.io/badge/python-3.11-blue.svg)
![PostgreSQL](https://img.shields.io/badge/postgresql-13%2B-blue.svg)
```

### D. Create Project Wiki (Optional)

1. Go to repo → "Wiki" tab
2. Create pages:
   - Home (project overview)
   - Installation Guide
   - API Documentation
   - Power BI Tutorial
   - FAQ

---

## TROUBLESHOOTING

### Issue 1: File Too Large Error

```
error: file is larger than 100 MB
```

**Solution:**
- Use Git LFS (see Step 6)
- Or exclude from Git and host elsewhere

### Issue 2: Permission Denied

```
Permission denied (publickey)
```

**Solution:**
```bash
# Set up SSH key
ssh-keygen -t ed25519 -C "sparajanashvili@gmail.com"

# Add to GitHub: Settings → SSH Keys → New SSH Key
# Paste contents of ~/.ssh/id_ed25519.pub
```

### Issue 3: Merge Conflict

**Solution:**
```bash
# Pull latest changes
git pull origin main

# Resolve conflicts in files
# Then:
git add .
git commit -m "Resolve merge conflict"
git push
```

---

## FINAL CHECKLIST

### Before Pushing to GitHub:

- [ ] Remove all credentials from code
- [ ] Create `.env.example` templates
- [ ] Add `.gitignore` file
- [ ] Take professional screenshots
- [ ] Update README with screenshots
- [ ] Test download instructions
- [ ] Verify links work
- [ ] Add license file (MIT recommended)
- [ ] Add topics/tags to repo
- [ ] Write clear commit messages

### After Pushing:

- [ ] Verify all files uploaded correctly
- [ ] Check README renders properly
- [ ] Test download process yourself
- [ ] Share repo link on LinkedIn
- [ ] Add to CV/resume
- [ ] Star your own repo (shows confidence)

---

## 📋 Quick Reference

### Essential Git Commands:

```bash
# Initial setup
git init
git add .
git commit -m "message"
git remote add origin [URL]
git push -u origin main

# Daily workflow
git status                    # Check changes
git add file.py              # Stage specific file
git add .                    # Stage all changes
git commit -m "description"  # Commit
git push                     # Upload to GitHub

# Update from GitHub
git pull                     # Download latest changes

# View history
git log --oneline            # Commit history
```

### Useful Links:

- **Your Repo:** https://github.com/sparajanashvili/german-housing-analytics
- **GitHub Docs:** https://docs.github.com
- **Git LFS:** https://git-lfs.github.com
- **Markdown Guide:** https://www.markdownguide.org

---

**You're now ready to showcase your project professionally on GitHub!** 🚀

**Author:** Soso Parajanashvili  
**Last Updated:** 2024
