import React, { useState } from 'react';
import { useTranslation } from 'react-i18next';
import { LoadingSpinner, ErrorMessage } from '../components/dashboard/Cards';

const BACKEND_URL = process.env.REACT_APP_BACKEND_URL;
const API = `${BACKEND_URL}/api`;

function DataExplorer() {
  const { t } = useTranslation();
  const [filters, setFilters] = useState({
    city: '',
    min_rent: '',
    max_rent: '',
    min_area: '',
    max_area: ''
  });
  const [results, setResults] = useState(null);
  const [loading, setLoading] = useState(false);
  const [error, setError] = useState(null);

  const handleSearch = async () => {
    try {
      setLoading(true);
      setError(null);
      
      const params = new URLSearchParams();
      // Capitalize first letter for city names (Berlin, Munich, etc.)
      if (filters.city) {
        const cityName = filters.city.charAt(0).toUpperCase() + filters.city.slice(1).toLowerCase();
        params.append('city', cityName);
      }
      if (filters.min_rent) params.append('min_rent', filters.min_rent);
      if (filters.max_rent) params.append('max_rent', filters.max_rent);
      if (filters.min_area) params.append('min_area', filters.min_area);
      if (filters.max_area) params.append('max_area', filters.max_area);
      params.append('limit', '100');

      const res = await fetch(`${API}/listings/search?${params}`);
      if (!res.ok) throw new Error('Search failed');
      
      setResults(await res.json());
    } catch (err) {
      setError(err.message);
    } finally {
      setLoading(false);
    }
  };

  const handleReset = () => {
    setFilters({
      city: '',
      min_rent: '',
      max_rent: '',
      min_area: '',
      max_area: ''
    });
    setResults(null);
  };

  return (
    <div className="max-w-[1400px] mx-auto px-4 sm:px-6 lg:px-8 py-8" data-testid="explorer-page">
      <div className="mb-8">
        <h1 className="text-4xl font-bold text-foreground mb-2">{t('explorer.title')}</h1>
        <p className="text-lg text-muted-foreground">{t('explorer.subtitle')}</p>
      </div>

      {/* Filters */}
      <div className="stat-card mb-6">
        <h3 className="text-lg font-semibold mb-4">Filters</h3>
        <div className="grid grid-cols-1 md:grid-cols-3 lg:grid-cols-5 gap-4 mb-4">
          <input
            type="text"
            placeholder={t('explorer.filter_city')}
            value={filters.city}
            onChange={(e) => setFilters({...filters, city: e.target.value})}
            className="px-3 py-2 border border-border rounded-lg focus:outline-none focus:ring-2 focus:ring-primary"
          />
          <input
            type="number"
            placeholder={t('explorer.filter_min_rent')}
            value={filters.min_rent}
            onChange={(e) => setFilters({...filters, min_rent: e.target.value})}
            className="px-3 py-2 border border-border rounded-lg focus:outline-none focus:ring-2 focus:ring-primary"
          />
          <input
            type="number"
            placeholder={t('explorer.filter_max_rent')}
            value={filters.max_rent}
            onChange={(e) => setFilters({...filters, max_rent: e.target.value})}
            className="px-3 py-2 border border-border rounded-lg focus:outline-none focus:ring-2 focus:ring-primary"
          />
          <input
            type="number"
            placeholder={t('explorer.filter_min_area')}
            value={filters.min_area}
            onChange={(e) => setFilters({...filters, min_area: e.target.value})}
            className="px-3 py-2 border border-border rounded-lg focus:outline-none focus:ring-2 focus:ring-primary"
          />
          <input
            type="number"
            placeholder={t('explorer.filter_max_area')}
            value={filters.max_area}
            onChange={(e) => setFilters({...filters, max_area: e.target.value})}
            className="px-3 py-2 border border-border rounded-lg focus:outline-none focus:ring-2 focus:ring-primary"
          />
        </div>
        <div className="flex gap-3">
          <button
            onClick={handleSearch}
            disabled={loading}
            className="px-5 py-2 bg-primary text-primary-foreground rounded-lg hover:bg-primary/90 transition-colors font-medium disabled:opacity-50"
            data-testid="search-button"
          >
            {loading ? 'Searching...' : t('explorer.btn_search')}
          </button>
          <button
            onClick={handleReset}
            className="px-5 py-2 bg-secondary text-foreground rounded-lg hover:bg-secondary/80 transition-colors font-medium"
          >
            {t('explorer.btn_reset')}
          </button>
        </div>
      </div>

      {/* Results */}
      {error && <ErrorMessage message={error} />}
      
      {loading && <LoadingSpinner />}

      {results && (
        <div className="stat-card">
          <div className="flex items-center justify-between mb-4">
            <h3 className="text-lg font-semibold">{t('explorer.results_total')}: {results.total.toLocaleString()}</h3>
            <p className="text-sm text-muted-foreground">Showing {results.results.length} of {results.total}</p>
          </div>
          <div className="overflow-x-auto">
            <table className="w-full text-sm">
              <thead className="border-b border-border">
                <tr className="text-left">
                  <th className="pb-3 font-medium">{t('explorer.table_city')}</th>
                  <th className="pb-3 font-medium text-right">{t('explorer.table_rent')}</th>
                  <th className="pb-3 font-medium text-right">{t('explorer.table_area')}</th>
                  <th className="pb-3 font-medium text-right">{t('explorer.table_rooms')}</th>
                  <th className="pb-3 font-medium text-right">{t('explorer.table_price_sqm')}</th>
                  <th className="pb-3 font-medium">Type</th>
                </tr>
              </thead>
              <tbody>
                {results.results.map((listing, idx) => (
                  <tr key={idx} className="border-b border-border/50 hover:bg-secondary/50 transition-colors">
                    <td className="py-3">{listing.city}</td>
                    <td className="py-3 text-right font-medium">€{listing.base_rent?.toFixed(2)}</td>
                    <td className="py-3 text-right">{listing.living_area?.toFixed(1)} m²</td>
                    <td className="py-3 text-right">{listing.rooms}</td>
                    <td className="py-3 text-right text-primary">€{listing.price_per_sqm?.toFixed(2)}</td>
                    <td className="py-3 text-xs text-muted-foreground">{listing.property_type || 'N/A'}</td>
                  </tr>
                ))}
              </tbody>
            </table>
          </div>
          {results.total > results.results.length && (
            <p className="text-sm text-muted-foreground mt-4 text-center">
              Showing first {results.results.length} results. Refine filters to see specific listings.
            </p>
          )}
        </div>
      )}
    </div>
  );
}

export default DataExplorer;
