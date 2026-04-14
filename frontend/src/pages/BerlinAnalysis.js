import React, { useState, useEffect } from 'react';
import { useTranslation } from 'react-i18next';
import { BarChart, Bar, XAxis, YAxis, CartesianGrid, Tooltip, ResponsiveContainer, PieChart, Pie, Cell, Legend } from 'recharts';
import { ChartCard, LoadingSpinner, ErrorMessage } from '../components/dashboard/Cards';

const BACKEND_URL = process.env.REACT_APP_BACKEND_URL;
const API = `${BACKEND_URL}/api`;

function BerlinAnalysis() {
  const { t } = useTranslation();
  const [districts, setDistricts] = useState([]);
  const [propertyTypes, setPropertyTypes] = useState([]);
  const [rentDistribution, setRentDistribution] = useState([]);
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState(null);

  useEffect(() => {
    fetchData();
  }, []);

  const fetchData = async () => {
    try {
      setLoading(true);
      const [districtsRes, typesRes, distRes] = await Promise.all([
        fetch(`${API}/stats/berlin/districts`),
        fetch(`${API}/stats/property-types?city=Berlin`),
        fetch(`${API}/stats/rent-distribution?city=Berlin`)
      ]);

      if (!districtsRes.ok || !typesRes.ok || !distRes.ok) throw new Error('Failed to fetch data');

      setDistricts(await districtsRes.json());
      setPropertyTypes(await typesRes.json());
      setRentDistribution(await distRes.json());
    } catch (err) {
      setError(err.message);
    } finally {
      setLoading(false);
    }
  };

  if (loading) return <LoadingSpinner />;
  if (error) return <div className="max-w-[1400px] mx-auto px-4 py-8"><ErrorMessage message={error} /></div>;

  const districtChartData = districts.slice(0, 10).map(d => ({
    name: d.district,
    rent: Math.round(d.avg_rent),
    price_sqm: parseFloat(d.avg_price_sqm.toFixed(2))
  }));

  const COLORS = ['#0e7490', '#1d4ed8', '#059669', '#e1b382', '#6b7280', '#dc2626'];

  return (
    <div className="max-w-[1400px] mx-auto px-4 sm:px-6 lg:px-8 py-8" data-testid="berlin-page">
      <div className="mb-8">
        <h1 className="text-4xl font-bold text-foreground mb-2">{t('berlin.title')}</h1>
        <p className="text-lg text-muted-foreground">{t('berlin.subtitle')}</p>
      </div>

      <div className="grid grid-cols-1 lg:grid-cols-2 gap-6">
        {/* Districts Chart */}
        <ChartCard title={t('berlin.section_districts')}>
          <ResponsiveContainer width="100%" height={350}>
            <BarChart data={districtChartData} layout="vertical">
              <CartesianGrid strokeDasharray="3 3" stroke="hsl(214 18% 88%)" />
              <XAxis type="number" tick={{ fill: 'hsl(215 14% 42%)' }} />
              <YAxis dataKey="name" type="category" tick={{ fill: 'hsl(215 14% 42%)', fontSize: 12 }} width={100} />
              <Tooltip 
                contentStyle={{ 
                  backgroundColor: 'white',
                  border: '1px solid hsl(214 18% 88%)',
                  borderRadius: '0.5rem'
                }}
              />
              <Bar dataKey="rent" fill="hsl(186 55% 34%)" radius={[0, 8, 8, 0]} />
            </BarChart>
          </ResponsiveContainer>
        </ChartCard>

        {/* Property Types */}
        <ChartCard title={t('berlin.section_property_types')}>
          <ResponsiveContainer width="100%" height={350}>
            <PieChart>
              <Pie
                data={propertyTypes.slice(0, 6)}
                cx="50%"
                cy="50%"
                labelLine={false}
                label={(entry) => `${entry.property_type}: ${entry.percentage}%`}
                outerRadius={100}
                fill="#8884d8"
                dataKey="count"
              >
                {propertyTypes.slice(0, 6).map((entry, index) => (
                  <Cell key={`cell-${index}`} fill={COLORS[index % COLORS.length]} />
                ))}
              </Pie>
              <Tooltip />
              <Legend />
            </PieChart>
          </ResponsiveContainer>
        </ChartCard>

        {/* Rent Distribution */}
        <ChartCard title={t('berlin.section_distribution')} className="lg:col-span-2">
          <ResponsiveContainer width="100%" height={300}>
            <BarChart data={rentDistribution}>
              <CartesianGrid strokeDasharray="3 3" stroke="hsl(214 18% 88%)" />
              <XAxis dataKey="rent_range" tick={{ fill: 'hsl(215 14% 42%)' }} />
              <YAxis tick={{ fill: 'hsl(215 14% 42%)' }} />
              <Tooltip 
                contentStyle={{ 
                  backgroundColor: 'white',
                  border: '1px solid hsl(214 18% 88%)',
                  borderRadius: '0.5rem'
                }}
              />
              <Bar dataKey="count" fill="hsl(32 55% 62%)" radius={[8, 8, 0, 0]} />
            </BarChart>
          </ResponsiveContainer>
        </ChartCard>
      </div>

      {/* District Table */}
      <div className="mt-8 stat-card">
        <h3 className="text-lg font-semibold mb-4">Top Berlin Districts by Average Rent</h3>
        <div className="overflow-x-auto">
          <table className="w-full text-sm">
            <thead className="border-b border-border">
              <tr className="text-left">
                <th className="pb-2 font-medium">District</th>
                <th className="pb-2 font-medium text-right">Listings</th>
                <th className="pb-2 font-medium text-right">Avg Rent</th>
                <th className="pb-2 font-medium text-right">Avg Area</th>
                <th className="pb-2 font-medium text-right">Price/m²</th>
              </tr>
            </thead>
            <tbody>
              {districts.slice(0, 15).map((district, idx) => (
                <tr key={idx} className="border-b border-border/50">
                  <td className="py-3">{district.district}</td>
                  <td className="py-3 text-right text-muted-foreground">{district.listings_count.toLocaleString()}</td>
                  <td className="py-3 text-right font-medium">€{district.avg_rent.toFixed(2)}</td>
                  <td className="py-3 text-right">{district.avg_area.toFixed(1)} m²</td>
                  <td className="py-3 text-right font-medium text-primary">€{district.avg_price_sqm.toFixed(2)}</td>
                </tr>
              ))}
            </tbody>
          </table>
        </div>
      </div>
    </div>
  );
}

export default BerlinAnalysis;
