import React, { useState, useEffect } from 'react';
import { useTranslation } from 'react-i18next';
import { BarChart, Bar, XAxis, YAxis, CartesianGrid, Tooltip, ResponsiveContainer, Cell } from 'recharts';
import { KpiCard, ChartCard, LoadingSpinner, ErrorMessage } from '../components/dashboard/Cards';

const BACKEND_URL = process.env.REACT_APP_BACKEND_URL;
const API = `${BACKEND_URL}/api`;

function Overview() {
  const { t } = useTranslation();
  const [stats, setStats] = useState(null);
  const [cities, setCities] = useState([]);
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState(null);

  useEffect(() => {
    fetchData();
  }, []);

  const fetchData = async () => {
    try {
      setLoading(true);
      const [statsRes, citiesRes] = await Promise.all([
        fetch(`${API}/stats/overview`),
        fetch(`${API}/stats/cities?limit=10`)
      ]);

      if (!statsRes.ok || !citiesRes.ok) throw new Error('Failed to fetch data');

      const statsData = await statsRes.json();
      const citiesData = await citiesRes.json();

      setStats(statsData);
      setCities(citiesData);
    } catch (err) {
      setError(err.message);
    } finally {
      setLoading(false);
    }
  };

  if (loading) return <LoadingSpinner />;
  if (error) return <div className="max-w-[1400px] mx-auto px-4 py-8"><ErrorMessage message={error} /></div>;

  const chartData = cities.map(city => ({
    name: city.city,
    value: Math.round(city.avg_rent),
    listings: city.listings_count
  }));

  return (
    <div className="" data-testid="overview-page">
      {/* Hero Section */}
      <div className="hero-wash py-12 sm:py-16 border-b border-border">
        <div className="max-w-[1400px] mx-auto px-4 sm:px-6 lg:px-8">
          <div className="grid grid-cols-1 lg:grid-cols-2 gap-8 items-center">
            <div>
              <h1 className="text-4xl sm:text-5xl lg:text-6xl font-bold text-foreground tracking-tight mb-4">
                {t('overview.title')}
              </h1>
              <p className="text-base md:text-lg text-muted-foreground mb-2">
                <strong>Time-Series Analysis (2018-2020):</strong> Market trends • Statistical insights • Business intelligence
              </p>
              <p className="text-sm text-muted-foreground mb-6">
                268,495 listings analyzed • SQL Analytics • Python (Pandas) • Power BI Integration
              </p>
              <div className="flex flex-wrap gap-3">
                <a href="/methodology" className="px-5 py-2.5 bg-secondary text-foreground rounded-lg hover:bg-secondary/80 transition-colors font-medium text-sm">
                  {t('overview.hero_cta_1')}
                </a>
                <a href="/downloads" className="px-5 py-2.5 bg-primary text-primary-foreground rounded-lg hover:bg-primary/90 transition-colors font-medium text-sm">
                  {t('overview.hero_cta_2')}
                </a>
              </div>
            </div>
            <div className="grid grid-cols-2 gap-3">
              <div className="stat-card">
                <p className="text-xs text-muted-foreground mb-1">Avg €/m²</p>
                <p className="text-2xl font-bold">€{stats?.avg_price_per_sqm.toFixed(2)}</p>
              </div>
              <div className="stat-card">
                <p className="text-xs text-muted-foreground mb-1">Listings</p>
                <p className="text-2xl font-bold">{stats?.total_listings.toLocaleString()}</p>
              </div>
            </div>
          </div>
        </div>
      </div>

      {/* Main Content */}
      <div className="max-w-[1400px] mx-auto px-4 sm:px-6 lg:px-8 py-8">
        {/* KPI Grid */}
        <div className="grid grid-cols-1 sm:grid-cols-2 lg:grid-cols-4 gap-4 mb-8">
          <KpiCard
            title={t('overview.kpi_avg_rent')}
            value={`€${stats.avg_base_rent.toFixed(2)}`}
            subtitle="Base rent (Kaltmiete)"
          />
          <KpiCard
            title={t('overview.kpi_median_rent')}
            value={`€${stats.median_base_rent.toFixed(2)}`}
            subtitle="Median across all cities"
          />
          <KpiCard
            title={t('overview.kpi_avg_area')}
            value={`${stats.avg_living_area.toFixed(1)} m²`}
            subtitle="Living space"
          />
          <KpiCard
            title={t('overview.kpi_cities')}
            value={stats.cities_count}
            subtitle="Cities analyzed"
          />
        </div>

        {/* Top Cities Chart */}
        <ChartCard title={t('overview.section_top_cities')}>
          <ResponsiveContainer width="100%" height={400}>
            <BarChart data={chartData}>
              <CartesianGrid strokeDasharray="3 3" stroke="hsl(214 18% 88%)" />
              <XAxis dataKey="name" tick={{ fill: 'hsl(215 14% 42%)' }} />
              <YAxis tick={{ fill: 'hsl(215 14% 42%)' }} />
              <Tooltip 
                contentStyle={{ 
                  backgroundColor: 'white',
                  border: '1px solid hsl(214 18% 88%)',
                  borderRadius: '0.5rem'
                }}
              />
              <Bar dataKey="value" fill="hsl(186 55% 34%)" radius={[8, 8, 0, 0]}>
                {chartData.map((entry, index) => (
                  <Cell key={`cell-${index}`} fill={entry.name === 'Berlin' ? 'hsl(32 55% 62%)' : 'hsl(186 55% 34%)'} />
                ))}
              </Bar>
            </BarChart>
          </ResponsiveContainer>
        </ChartCard>

        {/* Insights */}
        <div className="mt-8 grid grid-cols-1 md:grid-cols-3 gap-4">
          <div className="stat-card bg-blue-50">
            <h4 className="font-semibold text-sm mb-2">🏙️ Berlin Premium</h4>
            <p className="text-xs text-muted-foreground">Berlin has 3.9% of total listings with average rent 78% higher than the national average.</p>
          </div>
          <div className="stat-card bg-green-50">
            <h4 className="font-semibold text-sm mb-2">📊 Top Markets</h4>
            <p className="text-xs text-muted-foreground">Leipzig leads with 13,719 listings, followed by Chemnitz (12,557) and Berlin (10,388).</p>
          </div>
          <div className="stat-card bg-yellow-50">
            <h4 className="font-semibold text-sm mb-2">💰 Price Variation</h4>
            <p className="text-xs text-muted-foreground">Munich shows highest avg price/m² (€23.59), while eastern cities like Chemnitz average €5.18/m².</p>
          </div>
        </div>
      </div>
    </div>
  );
}

export default Overview;
