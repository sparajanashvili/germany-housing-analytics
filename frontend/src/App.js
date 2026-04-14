import React from 'react';
import { BrowserRouter, Routes, Route, NavLink } from 'react-router-dom';
import { useTranslation } from 'react-i18next';
import './i18n';
import './App.css';
import Overview from './pages/Overview';
import Trends from './pages/Trends';
import BerlinAnalysis from './pages/BerlinAnalysis';
import CityComparison from './pages/CityComparison';
import DataExplorer from './pages/DataExplorer';
import Downloads from './pages/Downloads';
import Methodology from './pages/Methodology';

function App() {
  const { t, i18n } = useTranslation();

  const toggleLanguage = () => {
    i18n.changeLanguage(i18n.language === 'en' ? 'de' : 'en');
  };

  const navItems = [
    { path: '/', key: 'overview' },
    { path: '/trends', key: 'trends' },
    { path: '/berlin', key: 'berlin' },
    { path: '/compare', key: 'compare' },
    { path: '/explorer', key: 'explorer' },
    { path: '/downloads', key: 'downloads' },
    { path: '/methodology', key: 'methodology' }
  ];

  return (
    <BrowserRouter>
      <div className="app-noise min-h-screen flex flex-col">
        {/* Header */}
        <header className="sticky top-0 z-50 bg-white/80 backdrop-blur-md border-b border-border">
          <div className="max-w-[1400px] mx-auto px-4 sm:px-6 lg:px-8">
            <div className="flex items-center justify-between h-16">
              {/* Logo */}
              <div className="flex-shrink-0">
                <h1 className="text-lg font-bold text-foreground">German Housing Analytics</h1>
                <p className="text-xs text-muted-foreground">by Soso Parajanashvili</p>
              </div>

              {/* Desktop Navigation */}
              <nav className="hidden md:flex space-x-1">
                {navItems.map(item => (
                  <NavLink
                    key={item.key}
                    to={item.path}
                    className={({ isActive }) =>
                      `px-3 py-2 rounded-lg text-sm font-medium transition-colors ${
                        isActive
                          ? 'bg-primary text-primary-foreground'
                          : 'text-muted-foreground hover:bg-secondary hover:text-foreground'
                      }`
                    }
                  >
                    {t(`nav.${item.key}`)}
                  </NavLink>
                ))}
              </nav>

              {/* Language Toggle */}
              <button
                onClick={toggleLanguage}
                className="px-4 py-2 rounded-lg bg-secondary text-sm font-medium hover:bg-secondary/80 transition-colors"
                data-testid="language-toggle"
              >
                {i18n.language === 'en' ? 'DE' : 'EN'}
              </button>
            </div>
          </div>
        </header>

        {/* Main Content */}
        <main className="flex-1">
          <Routes>
            <Route path="/" element={<Overview />} />
            <Route path="/trends" element={<Trends />} />
            <Route path="/berlin" element={<BerlinAnalysis />} />
            <Route path="/compare" element={<CityComparison />} />
            <Route path="/explorer" element={<DataExplorer />} />
            <Route path="/downloads" element={<Downloads />} />
            <Route path="/methodology" element={<Methodology />} />
          </Routes>
        </main>

        {/* Footer */}
        <footer className="bg-white border-t border-border mt-12">
          <div className="max-w-[1400px] mx-auto px-4 sm:px-6 lg:px-8 py-8">
            <div className="text-center text-sm text-muted-foreground space-y-2">
              <p className="font-medium text-foreground">{t('common.author')}</p>
              <p>{t('common.dataset_attribution')}</p>
              <div className="flex items-center justify-center gap-2 flex-wrap">
                <span className="px-2 py-1 bg-secondary rounded text-xs">SQL Analytics</span>
                <span className="px-2 py-1 bg-secondary rounded text-xs">Python (Pandas)</span>
                <span className="px-2 py-1 bg-secondary rounded text-xs">Statistical Analysis</span>
                <span className="px-2 py-1 bg-secondary rounded text-xs">Power BI</span>
                <span className="px-2 py-1 bg-secondary rounded text-xs">Data Visualization</span>
                <span className="px-2 py-1 bg-secondary rounded text-xs">ETL Pipeline</span>
              </div>
            </div>
          </div>
        </footer>
      </div>
    </BrowserRouter>
  );
}

export default App;
