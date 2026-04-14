import React from 'react';
import { useTranslation } from 'react-i18next';

const BACKEND_URL = process.env.REACT_APP_BACKEND_URL;
const API = `${BACKEND_URL}/api`;

function Downloads() {
  const { t } = useTranslation();

  const handleDownload = (type) => {
    window.open(`${API}/download/${type}`, '_blank');
  };

  return (
    <div className="max-w-[1400px] mx-auto px-4 sm:px-6 lg:px-8 py-8" data-testid="downloads-page">
      <div className="mb-8">
        <h1 className="text-4xl font-bold text-foreground mb-2">{t('downloads.title')}</h1>
        <p className="text-lg text-muted-foreground">{t('downloads.subtitle')}</p>
      </div>

      <div className="grid grid-cols-1 md:grid-cols-2 gap-6">
        {/* Power BI CSV */}
        <div className="stat-card hover:shadow-lg transition-shadow">
          <div className="flex items-start justify-between mb-4">
            <div>
              <h3 className="text-xl font-semibold text-foreground mb-2">{t('downloads.csv_title')}</h3>
              <p className="text-sm text-muted-foreground">{t('downloads.csv_desc')}</p>
            </div>
            <span className="text-4xl">📊</span>
          </div>
          <div className="mb-4">
            <p className="text-xs text-muted-foreground mb-2">What's included:</p>
            <ul className="text-xs text-muted-foreground space-y-1">
              <li>✓ 268,495 rental listings</li>
              <li>✓ Pre-formatted for Power BI import</li>
              <li>✓ City, rent, area, amenities data</li>
              <li>✓ Ready for immediate analysis</li>
            </ul>
          </div>
          <button
            onClick={() => handleDownload('powerbi-csv')}
            className="w-full px-5 py-3 bg-primary text-primary-foreground rounded-lg hover:bg-primary/90 transition-colors font-medium"
            data-testid="download-csv-button"
          >
            {t('downloads.btn_download')} CSV (583 MB)
          </button>
        </div>

        {/* SQL Export */}
        <div className="stat-card hover:shadow-lg transition-shadow">
          <div className="flex items-start justify-between mb-4">
            <div>
              <h3 className="text-xl font-semibold text-foreground mb-2">{t('downloads.sql_title')}</h3>
              <p className="text-sm text-muted-foreground">{t('downloads.sql_desc')}</p>
            </div>
            <span className="text-4xl">💾</span>
          </div>
          <div className="mb-4">
            <p className="text-xs text-muted-foreground mb-2">What's included:</p>
            <ul className="text-xs text-muted-foreground space-y-1">
              <li>✓ PostgreSQL schema (CREATE TABLE)</li>
              <li>✓ Optimized indexes for analytics</li>
              <li>✓ Import instructions</li>
              <li>✓ Schema documentation</li>
            </ul>
          </div>
          <button
            onClick={() => handleDownload('sql')}
            className="w-full px-5 py-3 bg-secondary text-foreground rounded-lg hover:bg-secondary/80 transition-colors font-medium"
            data-testid="download-sql-button"
          >
            {t('downloads.btn_download')} SQL (18 MB)
          </button>
        </div>
      </div>

      {/* Usage Instructions */}
      <div className="mt-8 stat-card bg-blue-50">
        <h3 className="text-lg font-semibold mb-3">💡 Quick Start Guide</h3>
        <div className="grid grid-cols-1 md:grid-cols-2 gap-6 text-sm">
          <div>
            <h4 className="font-medium mb-2">Power BI Setup:</h4>
            <ol className="space-y-1 text-muted-foreground list-decimal list-inside">
              <li>Download the CSV file</li>
              <li>Open Power BI Desktop</li>
              <li>Get Data → Text/CSV</li>
              <li>Select the downloaded file</li>
              <li>Start building dashboards!</li>
            </ol>
          </div>
          <div>
            <h4 className="font-medium mb-2">SQL Database Setup:</h4>
            <ol className="space-y-1 text-muted-foreground list-decimal list-inside">
              <li>Download the SQL file</li>
              <li>Create a PostgreSQL database</li>
              <li>Run: <code className="bg-white px-1 rounded">psql -d dbname -f file.sql</code></li>
              <li>Connect Power BI to PostgreSQL</li>
              <li>Query and analyze!</li>
            </ol>
          </div>
        </div>
      </div>

      {/* Attribution */}
      <div className="mt-6 stat-card border-l-4 border-accent">
        <p className="text-sm text-muted-foreground">
          <strong>Dataset Attribution:</strong> This data is sourced from ImmobilienScout24 rental listings (2019 snapshot). 
          Use for educational and portfolio purposes. Created by <strong>Soso Parajanashvili</strong>.
        </p>
      </div>
    </div>
  );
}

export default Downloads;
