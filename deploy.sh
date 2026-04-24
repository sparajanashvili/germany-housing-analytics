#!/bin/bash

# 🚀 ONE-COMMAND DEPLOYMENT SCRIPT
# Author: Soso Parajanashvili
# This script deploys your entire portfolio to Vercel in ONE command!

set -e  # Exit on any error

echo "════════════════════════════════════════════════════════════════"
echo "  🚀 German Housing Analytics - Auto Deployment"
echo "  📊 Portfolio by Soso Parajanashvili"
echo "════════════════════════════════════════════════════════════════"
echo ""

# Colors for output
GREEN='\033[0;32m'
BLUE='\033[0;34m'
YELLOW='\033[1;33m'
NC='\033[0m' # No Color

# Check if Vercel CLI is installed
if ! command -v vercel &> /dev/null; then
    echo -e "${YELLOW}📦 Installing Vercel CLI...${NC}"
    npm install -g vercel
    echo -e "${GREEN}✅ Vercel CLI installed!${NC}"
fi

echo -e "${BLUE}Step 1/4: Preparing project...${NC}"
cd "$(dirname "$0")"

# Update README with correct author
echo -e "${BLUE}Step 2/4: Setting up GitHub repository...${NC}"

# Initialize git if not already done
if [ ! -d ".git" ]; then
    git init
    git add .
    git commit -m "Initial commit: German Housing Market Analytics Portfolio"
    echo -e "${GREEN}✅ Git repository initialized${NC}"
else
    echo -e "${GREEN}✅ Git already initialized${NC}"
fi

# Add remote if not exists
if ! git remote get-url origin &> /dev/null; then
    git remote add origin https://github.com/sparajanashvili/german-housing-analytics.git
    echo -e "${GREEN}✅ GitHub remote added${NC}"
    echo -e "${YELLOW}⚠️  You'll need to create the GitHub repo manually at:${NC}"
    echo -e "${YELLOW}   https://github.com/sparajanashvili/german-housing-analytics${NC}"
else
    echo -e "${GREEN}✅ GitHub remote already configured${NC}"
fi

echo ""
echo -e "${BLUE}Step 3/4: Deploying FRONTEND to Vercel...${NC}"
cd frontend

# Deploy frontend
echo -e "${YELLOW}📤 Deploying frontend...${NC}"
vercel --prod --yes \
    --name berlin-housing-analytics \
    --build-env REACT_APP_BACKEND_URL=https://berlin-housing-api.vercel.app

FRONTEND_URL=$(vercel --prod 2>&1 | grep -o 'https://[^[:space:]]*' | tail -1)

echo -e "${GREEN}✅ Frontend deployed!${NC}"
echo -e "${GREEN}   URL: ${FRONTEND_URL}${NC}"

cd ..

echo ""
echo -e "${BLUE}Step 4/4: Deploying BACKEND to Vercel...${NC}"
cd backend

# Set environment variable
echo -e "${YELLOW}📤 Deploying backend with database connection...${NC}"
vercel --prod --yes \
    --name berlin-housing-api \
    --build-env DATABASE_URL=postgresql://postgres.grhwfkzsxbtbkevxbbdt:Emis1339superbigbabypia$@aws-0-eu-west-1.pooler.supabase.com:6543/postgres

BACKEND_URL=$(vercel --prod 2>&1 | grep -o 'https://[^[:space:]]*' | tail -1)

echo -e "${GREEN}✅ Backend deployed!${NC}"
echo -e "${GREEN}   URL: ${BACKEND_URL}${NC}"

cd ..

echo ""
echo "════════════════════════════════════════════════════════════════"
echo -e "${GREEN}  ✅ DEPLOYMENT COMPLETE!${NC}"
echo "════════════════════════════════════════════════════════════════"
echo ""
echo -e "${GREEN}📊 Your Portfolio URLs:${NC}"
echo -e "   Frontend: ${FRONTEND_URL}"
echo -e "   Backend:  ${BACKEND_URL}/docs"
echo ""
echo -e "${YELLOW}⚠️  IMPORTANT: Update frontend environment variable${NC}"
echo -e "   1. Go to: https://vercel.com/dashboard"
echo -e "   2. Select 'berlin-housing-analytics' project"
echo -e "   3. Settings → Environment Variables"
echo -e "   4. Set REACT_APP_BACKEND_URL = ${BACKEND_URL}"
echo -e "   5. Redeploy frontend"
echo ""
echo -e "${BLUE}📤 Push to GitHub:${NC}"
echo -e "   git push -u origin main"
echo ""
echo -e "${GREEN}🎉 Your portfolio is LIVE and ready for job applications!${NC}"
echo ""
