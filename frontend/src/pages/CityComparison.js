import React, { useState, useEffect } from 'react';
import { useTranslation } from 'react-i18next';
import { BarChart, Bar, XAxis, YAxis, CartesianGrid, Tooltip, ResponsiveContainer, Cell } from 'recharts';
import { ChartCard, LoadingSpinner, ErrorMessage } from '../components/dashboard/Cards';

const BACKEND_URL = process.env.REACT_APP_BACKEND_URL;
const API = `${BACKEND_URL}/api`;

function CityComparison() {
  const { t } = useTranslation();
  const [cities, setCities] = useState([]);
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState(null);

  useEffect(() => {
    fetchData();
  }, []);

  const fetchData = async () => {
    try {
      setLoading(true);
      const res = await fetch(`${API}/stats/cities?limit=15`);
      if (!res.ok) throw new Error('Failed to fetch data');
      setCities(await res.json());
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
    avgRent: Math.round(city.avg_rent),
    medianRent: Math.round(city.median_rent),
    priceSqm: parseFloat(city.avg_price_sqm.toFixed(2))
  }));

  return (
    <div className="max-w-[1400px] mx-auto px-4 sm:px-6 lg:px-8 py-8" data-testid="compare-page">
      <div className="mb-8">
        <h1 className="text-4xl font-bold text-foreground mb-2">{t('compare.title')}</h1>
        <p className="text-lg text-muted-foreground">{t('compare.subtitle')}</p>
      </div>

      {/* Chart */}
      <ChartCard title={t('compare.chart_title')} className="mb-8">
        <ResponsiveContainer width="100%" height={400}>
          <BarChart data={chartData}>
            <CartesianGrid strokeDasharray="3 3" stroke="hsl(214 18% 88%)" />
            <XAxis dataKey="name" tick={{ fill: 'hsl(215 14% 42%)', fontSize: 12 }} angle={-45} textAnchor="end" height={100} />
            <YAxis tick={{ fill: 'hsl(215 14% 42%)' }} />
            <Tooltip 
              contentStyle={{ 
                backgroundColor: 'white',
                border: '1px solid hsl(214 18% 88%)',
                borderRadius: '0.5rem'
              }}
            />
            <Bar dataKey="avgRent" fill="hsl(186 55% 34%)" radius={[8, 8, 0, 0]}>
              {chartData.map((entry, index) => (
                <Cell key={`cell-${index}`} fill={entry.name === 'Berlin' || entry.name === 'München' ? 'hsl(32 55% 62%)' : 'hsl(186 55% 34%)'} />
              ))}
            </Bar>
          </BarChart>
        </ResponsiveContainer>
      </ChartCard>

      {/* Comparison Table */}
      <div className="stat-card">
        <h3 className="text-lg font-semibold mb-4">Detailed City Comparison</h3>
        <div className="overflow-x-auto">
          <table className="w-full text-sm">
            <thead className="border-b border-border">
              <tr className="text-left">
                <th className="pb-3 font-medium">City</th>
                <th className="pb-3 font-medium text-right">Listings</th>
                <th className="pb-3 font-medium text-right">Avg Rent</th>
                <th className="pb-3 font-medium text-right">Median Rent</th>
                <th className="pb-3 font-medium text-right">Avg Area</th>
                <th className="pb-3 font-medium text-right">Price/m²</th>
              </tr>
            </thead>
            <tbody>
              {cities.map((city, idx) => (
                <tr key={idx} className="border-b border-border/50 hover:bg-secondary/50 transition-colors">
                  <td className="py-3 font-medium">{city.city}</td>
                  <td className="py-3 text-right text-muted-foreground">{city.listings_count.toLocaleString()}</td>
                  <td className="py-3 text-right font-medium">€{city.avg_rent.toFixed(2)}</td>
                  <td className="py-3 text-right">€{city.median_rent.toFixed(2)}</td>
                  <td className="py-3 text-right">{city.avg_area.toFixed(1)} m²</td>
                  <td className="py-3 text-right font-medium text-primary">€{city.avg_price_sqm.toFixed(2)}</td>
                </tr>
              ))}
            </tbody>
          </table>
        </div>
      </div>
    </div>
  );
}

export default CityComparison;
