import React from 'react';

export function KpiCard({ title, value, subtitle, trend, icon }) {
  return (
    <div className="stat-card" data-testid="kpi-card">
      <div className="flex items-start justify-between">
        <div className="flex-1">
          <p className="text-sm font-medium text-muted-foreground mb-1">{title}</p>
          <p className="text-3xl font-bold text-foreground" style={{fontVariantNumeric: 'tabular-nums'}}>
            {value}
          </p>
          {subtitle && (
            <p className="text-xs text-muted-foreground mt-1">{subtitle}</p>
          )}
        </div>
        {icon && <div className="text-primary text-2xl ml-2">{icon}</div>}
      </div>
      {trend && (
        <div className={`text-xs mt-2 ${trend.positive ? 'text-green-600' : 'text-red-600'}`}>
          {trend.value}
        </div>
      )}
    </div>
  );
}

export function ChartCard({ title, children, className = '' }) {
  return (
    <div className={`stat-card ${className}`} data-testid="chart-card">
      {title && (
        <h3 className="text-lg font-semibold text-foreground mb-4">{title}</h3>
      )}
      <div className="min-h-[280px]">
        {children}
      </div>
    </div>
  );
}

export function LoadingSpinner() {
  return (
    <div className="flex items-center justify-center p-8">
      <div className="animate-spin rounded-full h-12 w-12 border-b-2 border-primary"></div>
    </div>
  );
}

export function ErrorMessage({ message }) {
  return (
    <div className="bg-destructive/10 text-destructive px-4 py-3 rounded-lg" role="alert">
      <p className="font-medium">{message}</p>
    </div>
  );
}
