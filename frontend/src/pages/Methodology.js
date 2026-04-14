import React from 'react';
import { useTranslation } from 'react-i18next';

function Methodology() {
  const { t } = useTranslation();

  return (
    <div className="max-w-[1000px] mx-auto px-4 sm:px-6 lg:px-8 py-8" data-testid="methodology-page">
      <div className="mb-8">
        <h1 className="text-4xl font-bold text-foreground mb-2">{t('methodology.title')}</h1>
        <p className="text-lg text-muted-foreground">{t('methodology.subtitle')}</p>
      </div>

      {/* Data Source */}
      <section className="stat-card mb-6">
        <h2 className="text-2xl font-semibold mb-4">📊 {t('methodology.section_data')}</h2>
        <div className="prose prose-sm max-w-none text-muted-foreground">
          <p className="mb-3">
            This project uses the <strong>"Apartment rental offers in Germany"</strong> dataset from Kaggle, 
            originally scraped from <strong>ImmobilienScout24.de</strong>, Germany's largest real estate platform.
          </p>
          <ul className="list-disc list-inside space-y-2">
            <li><strong>Source:</strong> ImmobilienScout24 (Kaggle dataset by CorrieBar)</li>
            <li><strong>Time Period:</strong> 2019 snapshot</li>
            <li><strong>Total Listings:</strong> 268,495 rental apartments</li>
            <li><strong>Geographic Coverage:</strong> Nationwide (all German states)</li>
            <li><strong>Key Fields:</strong> Rent, area, location, property type, amenities</li>
          </ul>
        </div>
      </section>

      {/* ETL Process */}
      <section className="stat-card mb-6">
        <h2 className="text-2xl font-semibold mb-4">🔄 {t('methodology.section_etl')}</h2>
        <div className="prose prose-sm max-w-none text-muted-foreground">
          <h3 className="text-lg font-medium text-foreground mb-2">1. Data Extraction</h3>
          <p className="mb-3">Downloaded the dataset from Kaggle and performed initial exploration to understand data structure and quality.</p>

          <h3 className="text-lg font-medium text-foreground mb-2">2. Data Cleaning & Transformation</h3>
          <ul className="list-disc list-inside space-y-2 mb-3">
            <li><strong>Removed invalid data:</strong> Filtered out listings with missing critical fields (rent, area, city)</li>
            <li><strong>Outlier removal:</strong> Excluded unrealistic values (rent &lt;€100 or &gt;€10,000, area &lt;10m² or &gt;500m²)</li>
            <li><strong>Data type conversion:</strong> Standardized numeric fields, boolean flags, and date formats</li>
            <li><strong>Computed fields:</strong> Calculated price per square meter (base_rent / living_area)</li>
            <li><strong>Retention rate:</strong> 99.9% of original data retained after cleaning</li>
          </ul>

          <h3 className="text-lg font-medium text-foreground mb-2">3. Data Loading</h3>
          <p className="mb-3">
            Loaded cleaned data into a <strong>PostgreSQL database</strong> hosted on Supabase with:
          </p>
          <ul className="list-disc list-inside space-y-2">
            <li>Optimized schema design for analytics queries</li>
            <li>Composite indexes on frequently filtered columns (city, rent, area)</li>
            <li>Connection pooling for performance</li>
          </ul>
        </div>
      </section>

      {/* Tech Stack */}
      <section className="stat-card mb-6">
        <h2 className="text-2xl font-semibold mb-4">🛠️ {t('methodology.section_tech')}</h2>
        <div className="grid grid-cols-1 md:grid-cols-2 gap-4">
          <div>
            <h3 className="text-sm font-medium text-foreground mb-2">Backend</h3>
            <ul className="text-sm text-muted-foreground space-y-1">
              <li>• <strong>FastAPI:</strong> REST API framework</li>
              <li>• <strong>PostgreSQL:</strong> Relational database</li>
              <li>• <strong>SQLAlchemy:</strong> ORM & query builder</li>
              <li>• <strong>Pandas:</strong> Data processing</li>
              <li>• <strong>Python 3.11:</strong> Core language</li>
            </ul>
          </div>
          <div>
            <h3 className="text-sm font-medium text-foreground mb-2">Frontend</h3>
            <ul className="text-sm text-muted-foreground space-y-1">
              <li>• <strong>React:</strong> UI framework</li>
              <li>• <strong>Recharts:</strong> Data visualization</li>
              <li>• <strong>Tailwind CSS:</strong> Styling</li>
              <li>• <strong>i18next:</strong> Internationalization (EN/DE)</li>
              <li>• <strong>React Router:</strong> Navigation</li>
            </ul>
          </div>
        </div>
      </section>

      {/* Key Insights */}
      <section className="stat-card bg-accent/10">
        <h2 className="text-2xl font-semibold mb-4">💡 Key Findings</h2>
        <div className="grid grid-cols-1 md:grid-cols-3 gap-4 text-sm">
          <div>
            <h4 className="font-medium text-foreground mb-2">Geographic Distribution</h4>
            <p className="text-muted-foreground">
              Leipzig, Chemnitz, and Berlin lead in listing volume. Eastern German cities dominate the dataset.
            </p>
          </div>
          <div>
            <h4 className="font-medium text-foreground mb-2">Price Disparity</h4>
            <p className="text-muted-foreground">
              Munich (€23.59/m²) and Frankfurt (€18.82/m²) show 3-4x higher prices than eastern cities like Chemnitz (€5.18/m²).
            </p>
          </div>
          <div>
            <h4 className="font-medium text-foreground mb-2">Berlin Market</h4>
            <p className="text-muted-foreground">
              10,388 listings with €1,151.91 average rent and €14.37/m², positioning Berlin as a premium market.
            </p>
          </div>
        </div>
      </section>

      {/* Author */}
      <div className="mt-8 text-center text-sm text-muted-foreground">
        <p>👨‍💻 Created by <strong className="text-foreground">Soso Parajanashvili</strong></p>
        <p className="mt-1">Data Analytics Portfolio Project • 2024</p>
      </div>
    </div>
  );
}

export default Methodology;
