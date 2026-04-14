# 🚀 Deploy to Vercel - Complete Guide

## Overview

This guide shows you how to deploy your German Housing Analytics portfolio to Vercel for free hosting with your custom domain.

---

## Prerequisites

- GitHub account
- Vercel account (free - sign up at vercel.com)
- Your Supabase PostgreSQL database (already set up)

---

## Step 1: Download Your Project

### Option A: Use Emergent's Download Feature
1. In your Emergent dashboard, click the **"Download Project"** button
2. Extract the ZIP file to your computer

### Option B: Manual Download (if needed)
Download these key folders:
- `/app/frontend` - React application
- `/app/backend` - FastAPI application  
- `/app/data` - Dataset files
- `/app/docs` - Documentation
- `/app/README.md`

---

## Step 2: Prepare for Vercel

### A. Create Repository Structure

Your project should look like this:
```
german-housing-analytics/
├── frontend/           # React app (deploy this to Vercel)
├── backend/           # FastAPI (deploy separately or use Vercel serverless)
├── data/
├── docs/
└── README.md
```

### B. Update Frontend for Vercel

1. **Create `vercel.json` in `/frontend/`:**

```json
{
  "buildCommand": "yarn build",
  "outputDirectory": "build",
  "framework": "create-react-app",
  "rewrites": [
    { "source": "/(.*)", "destination": "/index.html" }
  ]
}
```

2. **Update Environment Variables:**

Create `/frontend/.env.production`:
```
REACT_APP_BACKEND_URL=https://your-backend-url.vercel.app
```

---

## Step 3: Push to GitHub

1. **Initialize Git Repository:**

```bash
cd german-housing-analytics
git init
git add .
git commit -m "Initial commit: German Housing Analytics Portfolio"
```

2. **Create GitHub Repository:**
- Go to https://github.com/sparajanashvili
- Click "New Repository"
- Name it: `german-housing-analytics`
- Make it **Public** (for portfolio visibility)
- Do NOT initialize with README (you already have one)

3. **Push to GitHub:**

```bash
git remote add origin https://github.com/sparajanashvili/german-housing-analytics.git
git branch -M main
git push -u origin main
```

---

## Step 4: Deploy Frontend to Vercel

### A. Connect to Vercel

1. Go to https://vercel.com
2. Click "Sign Up" (use your GitHub account)
3. Click "Add New Project"
4. Import your `german-housing-analytics` repository

### B. Configure Deployment

**Framework Preset:** Create React App  
**Root Directory:** `frontend`  
**Build Command:** `yarn build`  
**Output Directory:** `build`

**Environment Variables:**
```
REACT_APP_BACKEND_URL = https://your-backend-url.vercel.app
```

### C. Deploy

1. Click **"Deploy"**
2. Wait 2-3 minutes for build
3. Your site will be live at: `https://german-housing-analytics.vercel.app`

---

## Step 5: Deploy Backend to Vercel (Serverless)

### Option A: Vercel Serverless (Recommended)

1. **Create `/backend/api/index.py`:**

```python
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
import sys
import os

# Add parent directory to path
sys.path.insert(0, os.path.dirname(os.path.dirname(__file__)))

from server import app

# Export for Vercel
handler = app
```

2. **Create `/backend/vercel.json`:**

```json
{
  "builds": [
    {
      "src": "api/index.py",
      "use": "@vercel/python"
    }
  ],
  "routes": [
    {
      "src": "/(.*)",
      "dest": "api/index.py"
    }
  ]
}
```

3. **Add to `/backend/requirements.txt`:**
(Already done - just verify all dependencies are listed)

4. **Deploy Backend:**
- In Vercel dashboard, click "Add New Project"
- Select same GitHub repo
- Root Directory: `backend`
- Framework: Other
- Environment Variables:
  ```
  DATABASE_URL = your_supabase_connection_string
  ```

### Option B: Use Railway/Render for Backend (Alternative)

If Vercel serverless has issues with async operations:

**Railway.app (Free tier):**
1. Sign up at railway.app
2. New Project → Deploy from GitHub
3. Select `backend` folder
4. Add environment variables
5. Railway will auto-detect FastAPI

**Render.com (Free tier):**
1. Sign up at render.com  
2. New Web Service → Connect GitHub
3. Build: `pip install -r requirements.txt`
4. Start: `uvicorn server:app --host 0.0.0.0 --port $PORT`
5. Add environment variables

---

## Step 6: Update Frontend with Backend URL

1. After backend is deployed, copy its URL
2. In Vercel dashboard (frontend project):
   - Go to **Settings** → **Environment Variables**
   - Update `REACT_APP_BACKEND_URL` with your backend URL
   - Click **"Redeploy"**

---

## Step 7: Custom Domain (Optional)

### Add Custom Domain to Vercel:

1. Buy domain (e.g., from Namecheap, Google Domains)
2. In Vercel project settings:
   - Click **"Domains"**
   - Add your domain: `housing-analytics.sosoparajanashvili.com`
3. Update DNS records as instructed by Vercel
4. SSL certificate auto-configured ✅

---

## Step 8: Optimize for Production

### A. Frontend Optimizations

1. **Remove development dependencies:**
```bash
cd frontend
yarn build
# Verify build size
```

2. **Enable caching in `vercel.json`:**
```json
{
  "headers": [
    {
      "source": "/static/(.*)",
      "headers": [
        {
          "key": "Cache-Control",
          "value": "public, max-age=31536000, immutable"
        }
      ]
    }
  ]
}
```

### B. Backend Optimizations

1. **Add connection pooling**
2. **Enable compression**
3. **Set up monitoring**

---

## Troubleshooting

### Issue: Build Fails
**Solution:** Check Vercel build logs
- Ensure all dependencies in `package.json`/`requirements.txt`
- Verify Node version (check `.nvmrc` or `package.json` engines)

### Issue: API Calls Failing
**Solution:** Check CORS settings
- Ensure backend allows frontend domain in CORS origins
- Verify environment variables are set correctly

### Issue: Database Connection Fails
**Solution:** Check Supabase settings
- Use **Transaction Pooler** URL (port 6543)
- Add Vercel IP to Supabase allowed IPs (if needed)
- Verify `DATABASE_URL` environment variable

---

## Final Checklist ✅

- [ ] Code pushed to GitHub (public repository)
- [ ] Frontend deployed to Vercel
- [ ] Backend deployed (Vercel/Railway/Render)
- [ ] Environment variables configured
- [ ] Frontend connected to backend
- [ ] Database connection working
- [ ] All pages loading correctly
- [ ] Downloads working (Power BI CSV)
- [ ] Custom domain added (optional)
- [ ] README updated with live URL
- [ ] Project added to LinkedIn

---

## Share Your Portfolio

### LinkedIn Post Template:

```
🚀 Excited to share my latest project: German Housing Market Analytics!

📊 Analyzed 268,495 rental listings across Germany with a focus on Berlin
🛠️ Tech Stack: PostgreSQL, Python (Pandas), FastAPI, React, Power BI
💡 Key Insights: 4.5x price difference between East and West Germany

🔗 Live Demo: https://your-vercel-url.vercel.app
💻 GitHub: https://github.com/sparajanashvili/german-housing-analytics

Feedback welcome! 🙌

#DataAnalytics #PostgreSQL #Python #React #PowerBI #DataScience
```

### Update Your CV:

**Projects Section:**
```
German Housing Market Analytics (2024)
• Analyzed 268k+ rental listings using PostgreSQL and Python
• Built ETL pipeline processing ImmobilienScout24 data
• Developed interactive React dashboard with bilingual support
• Created Power BI integration for business intelligence
• Tech: PostgreSQL, Python (Pandas), FastAPI, React, Recharts
• Live: https://your-url.vercel.app
• GitHub: github.com/sparajanashvili/german-housing-analytics
```

---

## Need Help?

If you encounter issues:
1. Check Vercel deployment logs
2. Verify environment variables
3. Test backend API endpoints directly
4. Check browser console for frontend errors

---

**Congratulations! Your portfolio is now live and accessible to recruiters worldwide! 🎉**
