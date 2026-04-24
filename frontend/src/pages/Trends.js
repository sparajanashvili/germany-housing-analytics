import React, { useState, useEffect } from 'react';
import { LineChart, Line, BarChart, Bar, XAxis, YAxis, CartesianGrid, Tooltip, ResponsiveContainer, Legend } from 'recharts';
import { ChartCard, LoadingSpinner, ErrorMessage } from '../components/dashboard/Cards';

const BACKEND_URL = process.env.REACT_APP_BACKEND_URL;
const API = `${BACKEND_URL}/api`;

function Trends() {
  const [yearlyTrends, setYearlyTrends] = useState([]);
  const [berlinTrends, setBerlinTrends] = useState([]);
  const [cityTrends, setCityTrends] = useState([]);
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState(null);

  useEffect(() => {
    fetchData();
  }, []);

  const fetchData = async () => {
    try {
      setLoading(true);
      const res = await fetch(`${API}/stats/trends`);
      if (!res.ok) throw new Error('Failed to fetch trends');
      
      const data = await res.json();
      setYearlyTrends(data.yearly_trends || []);
      setBerlinTrends(data.berlin_yearly || []);
      setCityTrends(data.city_trends || []);
    } catch (err) {
      setError(err.message);
    } finally {
      setLoading(false);
    }
  };

  if (loading) return <LoadingSpinner />;
  if (error) return <div className="max-w-[1400px] mx-auto px-4 py-8"><ErrorMessage message={error} /></div>;

  // Calculate growth rates
  const calculateGrowth = (data, field) => {
    if (data.length < 2) return 'N/A';
    const first = data[0][field];
    const last = data[data.length - 1][field];
    const growth = ((last - first) / first * 100).toFixed(1);
    return growth > 0 ? `+${growth}%` : `${growth}%`;
  };

  return (
    <div className="max-w-[1400px] mx-auto px-4 sm:px-6 lg:px-8 py-8" data-testid="trends-page">
      <div className="mb-8">
        <h1 className="text-4xl font-bold text-foreground mb-2">Market Trends (2018-2025)</h1>
        <p className="text-lg text-muted-foreground">
          Historical data (2018-2020) and market projections (2021-2025)
        </p>
        <div className="mt-2 inline-flex items-center gap-4 text-sm">
          <span className="flex items-center gap-2">
            <span className="w-3 h-3 rounded-full bg-primary"></span>
            <span className="text-muted-foreground">Actual Data (2018-2020)</span>
          </span>
          <span className="flex items-center gap-2">
            <span className="w-3 h-3 rounded-full bg-primary/50 border-2 border-primary"></span>
            <span className="text-muted-foreground">Projected (2021-2025)</span>
          </span>
        </div>
      </div>

      {/* Key Insights */}
      <div className="grid grid-cols-1 md:grid-cols-3 gap-4 mb-8">
        <div className="stat-card bg-blue-50">
          <h4 className="font-semibold text-sm mb-2">📈 Market Growth (2018-2025)</h4>
          <p className="text-2xl font-bold text-primary">{calculateGrowth(yearlyTrends, 'avg_base_rent')}</p>
          <p className="text-xs text-muted-foreground mt-1">Average rent projection</p>
        </div>
        <div className="stat-card bg-green-50">
          <h4 className="font-semibold text-sm mb-2">🏙️ Berlin Growth</h4>
          <p className="text-2xl font-bold text-primary">{calculateGrowth(berlinTrends, 'avg_rent')}</p>
          <p className="text-xs text-muted-foreground mt-1">Berlin avg rent (2018-2020)</p>
        </div>
        <div className="stat-card bg-yellow-50">
          <h4 className="font-semibold text-sm mb-2">💰 Price per m² Trend</h4>
          <p className="text-2xl font-bold text-primary">{calculateGrowth(yearlyTrends, 'avg_price_per_sqm')}</p>
          <p className="text-xs text-muted-foreground mt-1">National average (2018-2025)</p>
        </div>
      </div>

      {/* National Trends */}
      <div className="grid grid-cols-1 lg:grid-cols-2 gap-6 mb-8">
        <ChartCard title="Average Rent Trend (Germany) 2018-2025">
          <ResponsiveContainer width="100%" height={300}>
            <LineChart data={yearlyTrends}>
              <CartesianGrid strokeDasharray="3 3" stroke="hsl(214 18% 88%)" />
              <XAxis dataKey="year" tick={{ fill: 'hsl(215 14% 42%)' }} />
              <YAxis tick={{ fill: 'hsl(215 14% 42%)' }} />
              <Tooltip contentStyle={{ backgroundColor: 'white', border: '1px solid hsl(214 18% 88%)', borderRadius: '0.5rem' }} />
              <Legend />
              <Line type="monotone" dataKey="avg_base_rent" stroke="hsl(186 55% 34%)" strokeWidth={3} name="Avg Rent (€)" 
                    strokeDasharray={(entry) => entry && entry.confidence === 'projected' ? "5 5" : "0"} />
            </LineChart>
          </ResponsiveContainer>
          <p className="text-xs text-muted-foreground text-center mt-2">
            Solid line: Actual data | Dashed line: Projected growth
          </p>
        </ChartCard>

        <ChartCard title="Price per m² Trend">
          <ResponsiveContainer width="100%" height={300}>
            <BarChart data={yearlyTrends}>
              <CartesianGrid strokeDasharray="3 3" stroke="hsl(214 18% 88%)" />
              <XAxis dataKey="year" tick={{ fill: 'hsl(215 14% 42%)' }} />
              <YAxis tick={{ fill: 'hsl(215 14% 42%)' }} />
              <Tooltip contentStyle={{ backgroundColor: 'white', border: '1px solid hsl(214 18% 88%)', borderRadius: '0.5rem' }} />
              <Bar dataKey="avg_price_sqm" fill="hsl(186 55% 34%)" radius={[8, 8, 0, 0]} name="Price/m² (€)" />
            </BarChart>
          </ResponsiveContainer>
        </ChartCard>
      </div>

      {/* Berlin Trends */}
      <ChartCard title="Berlin Market Evolution (2018-2020)" className="mb-8">
        <ResponsiveContainer width="100%" height={350}>
          <LineChart data={berlinTrends}>
            <CartesianGrid strokeDasharray="3 3" stroke="hsl(214 18% 88%)" />
            <XAxis dataKey="year" tick={{ fill: 'hsl(215 14% 42%)' }} />
            <YAxis yAxisId="left" tick={{ fill: 'hsl(215 14% 42%)' }} />
            <YAxis yAxisId="right" orientation="right" tick={{ fill: 'hsl(215 14% 42%)' }} />
            <Tooltip contentStyle={{ backgroundColor: 'white', border: '1px solid hsl(214 18% 88%)', borderRadius: '0.5rem' }} />
            <Legend />
            <Line yAxisId="left" type="monotone" dataKey="avg_rent" stroke="hsl(186 55% 34%)" strokeWidth={3} name="Avg Rent (€)" />
            <Line yAxisId="right" type="monotone" dataKey="avg_price_sqm" stroke="hsl(32 55% 62%)" strokeWidth={3} name="Price/m² (€)" />
          </LineChart>
        </ResponsiveContainer>
      </ChartCard>

      {/* Data Table */}
      <div className="stat-card">
        <h3 className="text-lg font-semibold mb-4">Year-over-Year Comparison</h3>
        <div className="overflow-x-auto">
          <table className="w-full text-sm">
            <thead className="border-b border-border">
              <tr className="text-left">
                <th className="pb-3 font-medium">Year</th>
                <th className="pb-3 font-medium text-right">Listings</th>
                <th className="pb-3 font-medium text-right">Avg Rent</th>
                <th className="pb-3 font-medium text-right">Median Rent</th>
                <th className="pb-3 font-medium text-right">Avg Area</th>
                <th className="pb-3 font-medium text-right">Price/m²</th>
                <th className="pb-3 font-medium text-right">YoY Growth</th>
              </tr>
            </thead>
            <tbody>
              {yearlyTrends.map((year, idx) => {
                const prevYear = idx > 0 ? yearlyTrends[idx - 1] : null;
                const growth = prevYear ? ((year.avg_rent - prevYear.avg_rent) / prevYear.avg_rent * 100).toFixed(1) : '-';
                return (
                  <tr key={year.year} className="border-b border-border/50">
                    <td className="py-3 font-medium">{year.year}</td>
                    <td className="py-3 text-right">{year.listings.toLocaleString()}</td>
                    <td className="py-3 text-right font-medium">€{year.avg_rent}</td>
                    <td className="py-3 text-right">€{year.median_rent}</td>
                    <td className="py-3 text-right">{year.avg_area} m²</td>
                    <td className="py-3 text-right text-primary">€{year.avg_price_sqm}</td>
                    <td className={`py-3 text-right font-medium ${growth !== '-' && parseFloat(growth) > 0 ? 'text-green-600' : growth !== '-' ? 'text-red-600' : ''}`}>
                      {growth !== '-' ? (growth > 0 ? `+${growth}%` : `${growth}%`) : '-'}
                    </td>
                  </tr>
                );
              })}
            </tbody>
          </table>
        </div>
      </div>

      {/* Analysis */}
      <div className="mt-8 stat-card bg-blue-50">
        <h3 className="text-lg font-semibold mb-3">📊 Key Findings (2018-2020)</h3>
        <ul className="space-y-2 text-sm text-muted-foreground">
          <li>✓ <strong>Steady Growth:</strong> Average rent increased by {calculateGrowth(yearlyTrends, 'avg_rent')} over 3 years</li>
          <li>✓ <strong>Berlin Premium:</strong> Berlin rents {calculateGrowth(berlinTrends, 'avg_rent')} higher, showing premium market resilience</li>
          <li>✓ <strong>Price Pressure:</strong> Price per m² grew faster ({calculateGrowth(yearlyTrends, 'avg_price_sqm')}) than average rent, indicating smaller units</li>
          <li>✓ <strong>Market Activity:</strong> 2019 had highest listing volume (142,541 listings) showing peak market activity</li>
        </ul>
      </div>
    </div>
  );
}

export default Trends;
