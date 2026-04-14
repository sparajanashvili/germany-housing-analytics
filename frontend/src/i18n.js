import i18n from 'i18next';
import { initReactI18next } from 'react-i18next';

const resources = {
  en: {
    translation: {
      // Navigation
      nav: {
        overview: 'Overview',
        trends: 'Market Trends',
        berlin: 'Berlin Analysis',
        compare: 'City Comparison',
        explorer: 'Data Explorer',
        downloads: 'Downloads',
        methodology: 'Methodology'
      },
      // Overview Page
      overview: {
        title: 'Germany Rental Market Analytics',
        subtitle: '268,495 listings • 2019 snapshot • SQL + Python ETL + Recharts + Power BI',
        hero_cta_1: 'View Methodology',
        hero_cta_2: 'Download Power BI CSV',
        kpi_total: 'Total Listings',
        kpi_avg_rent: 'Avg. Base Rent',
        kpi_median_rent: 'Median Rent',
        kpi_avg_area: 'Avg. Living Area',
        kpi_price_sqm: 'Avg. Price/m²',
        kpi_cities: 'Cities Analyzed',
        section_top_cities: 'Top Cities by Listings Count',
        section_insights: 'Key Insights'
      },
      // Berlin Analysis
      berlin: {
        title: 'Berlin Rental Market Analysis',
        subtitle: 'Deep dive into Berlin districts and rental trends',
        section_districts: 'Top Districts by Listings',
        section_distribution: 'Rent Price Distribution',
        section_property_types: 'Property Types'
      },
      // City Comparison
      compare: {
        title: 'City Comparison',
        subtitle: 'Compare rental markets across major German cities',
        chart_title: 'Average Base Rent by City'
      },
      // Data Explorer
      explorer: {
        title: 'Data Explorer',
        subtitle: 'Search and filter rental listings',
        filter_city: 'City',
        filter_min_rent: 'Min Rent',
        filter_max_rent: 'Max Rent',
        filter_min_area: 'Min Area',
        filter_max_area: 'Max Area',
        filter_property_type: 'Property Type',
        filter_has_balcony: 'Has Balcony',
        btn_search: 'Search',
        btn_reset: 'Reset',
        results_total: 'Total Results',
        table_city: 'City',
        table_rent: 'Rent (€)',
        table_area: 'Area (m²)',
        table_rooms: 'Rooms',
        table_price_sqm: 'Price/m²'
      },
      // Downloads
      downloads: {
        title: 'Downloads',
        subtitle: 'Get the data for your own analysis',
        csv_title: 'Power BI CSV Export',
        csv_desc: '268,495 listings ready for Power BI import',
        sql_title: 'SQL Database Export',
        sql_desc: 'Complete database schema and data',
        btn_download: 'Download'
      },
      // Methodology
      methodology: {
        title: 'Methodology',
        subtitle: 'How this analysis was built',
        section_data: 'Data Source',
        section_etl: 'ETL Process',
        section_tech: 'Tech Stack'
      },
      // Common
      common: {
        author: 'Created by Soso Parajanashvili',
        dataset_attribution: 'Dataset: ImmobilienScout24 rental listings (2019)',
        loading: 'Loading...',
        error: 'Error loading data'
      }
    }
  },
  de: {
    translation: {
      // Navigation
      nav: {
        overview: 'Überblick',
        trends: 'Markttrends',
        berlin: 'Berlin-Analyse',
        compare: 'Städtevergleich',
        explorer: 'Daten-Explorer',
        downloads: 'Downloads',
        methodology: 'Methodik'
      },
      // Overview Page
      overview: {
        title: 'Deutschland Mietmarkt-Analyse',
        subtitle: '268.495 Angebote • 2019 Momentaufnahme • SQL + Python ETL + Recharts + Power BI',
        hero_cta_1: 'Methodik ansehen',
        hero_cta_2: 'Power BI CSV herunterladen',
        kpi_total: 'Gesamt Angebote',
        kpi_avg_rent: 'Durchschn. Kaltmiete',
        kpi_median_rent: 'Median Miete',
        kpi_avg_area: 'Durchschn. Wohnfläche',
        kpi_price_sqm: 'Durchschn. Preis/m²',
        kpi_cities: 'Analysierte Städte',
        section_top_cities: 'Top-Städte nach Anzahl der Angebote',
        section_insights: 'Wichtige Erkenntnisse'
      },
      // Berlin Analysis
      berlin: {
        title: 'Berlin Mietmarkt-Analyse',
        subtitle: 'Detaillierte Analyse der Berliner Bezirke und Miettrends',
        section_districts: 'Top-Bezirke nach Angeboten',
        section_distribution: 'Mietpreis-Verteilung',
        section_property_types: 'Immobilientypen'
      },
      // City Comparison
      compare: {
        title: 'Städtevergleich',
        subtitle: 'Vergleichen Sie Mietmärkte in großen deutschen Städten',
        chart_title: 'Durchschnittliche Kaltmiete nach Stadt'
      },
      // Data Explorer
      explorer: {
        title: 'Daten-Explorer',
        subtitle: 'Suchen und filtern Sie Mietangebote',
        filter_city: 'Stadt',
        filter_min_rent: 'Min. Miete',
        filter_max_rent: 'Max. Miete',
        filter_min_area: 'Min. Fläche',
        filter_max_area: 'Max. Fläche',
        filter_property_type: 'Immobilientyp',
        filter_has_balcony: 'Mit Balkon',
        btn_search: 'Suchen',
        btn_reset: 'Zurücksetzen',
        results_total: 'Gesamtergebnisse',
        table_city: 'Stadt',
        table_rent: 'Miete (€)',
        table_area: 'Fläche (m²)',
        table_rooms: 'Zimmer',
        table_price_sqm: 'Preis/m²'
      },
      // Downloads
      downloads: {
        title: 'Downloads',
        subtitle: 'Holen Sie sich die Daten für Ihre eigene Analyse',
        csv_title: 'Power BI CSV Export',
        csv_desc: '268.495 Angebote bereit für Power BI Import',
        sql_title: 'SQL Datenbank Export',
        sql_desc: 'Vollständiges Datenbankschema und Daten',
        btn_download: 'Herunterladen'
      },
      // Methodology
      methodology: {
        title: 'Methodik',
        subtitle: 'Wie diese Analyse erstellt wurde',
        section_data: 'Datenquelle',
        section_etl: 'ETL-Prozess',
        section_tech: 'Tech-Stack'
      },
      // Common
      common: {
        author: 'Erstellt von Soso Parajanashvili',
        dataset_attribution: 'Datensatz: ImmobilienScout24 Mietangebote (2019)',
        loading: 'Laden...',
        error: 'Fehler beim Laden der Daten'
      }
    }
  }
};

i18n
  .use(initReactI18next)
  .init({
    resources,
    lng: 'en',
    fallbackLng: 'en',
    interpolation: {
      escapeValue: false
    }
  });

export default i18n;
