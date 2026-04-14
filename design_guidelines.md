{
  "project": {
    "name": "German Housing Market Analytics Portfolio (Berlin Focus)",
    "author_credit": "Created by Soso Parajanashvili",
    "audience": ["Recruiters", "Hiring managers", "Data teams"],
    "brand_attributes": ["trustworthy", "methodical", "data-first", "quietly confident", "LinkedIn-screenshot-ready"],
    "bilingual": {
      "enabled": true,
      "languages": ["en", "de"],
      "toggle_location": "Top-right of header (desktop) / inside mobile sheet menu",
      "copy_tone": {
        "en": "concise, analytical, recruiter-friendly",
        "de": "formal, clear, not overly casual"
      }
    }
  },
  "visual_personality": {
    "style_fusion": [
      "Swiss/International Typographic Style (grid discipline, strong hierarchy)",
      "Bento dashboard layout (KPI tiles + charts)",
      "Soft industrial real-estate editorial (warm sand accents + architectural imagery)",
      "Subtle glassmorphism only for hero/header accents (NOT for reading-heavy cards)"
    ],
    "do_not": [
      "No centered app-wide layout",
      "No loud gradients or neon colors",
      "No purple branding",
      "No external brand marks (no 'Emergent')"
    ]
  },
  "design_tokens": {
    "notes": "Use CSS variables in index.css :root to override shadcn defaults. Keep backgrounds light for recruiter readability.",
    "color_system": {
      "backgrounds": {
        "app_bg": "hsl(210 20% 98%)",
        "app_bg_alt": "hsl(210 16% 96%)",
        "surface": "hsl(0 0% 100%)",
        "surface_2": "hsl(210 20% 99%)"
      },
      "text": {
        "foreground": "hsl(222 22% 12%)",
        "muted_foreground": "hsl(215 14% 42%)",
        "subtle": "hsl(215 12% 55%)"
      },
      "brand": {
        "primary": "hsl(186 55% 34%)",
        "primary_hover": "hsl(186 55% 30%)",
        "primary_foreground": "hsl(0 0% 100%)",
        "accent": "hsl(32 55% 62%)",
        "accent_foreground": "hsl(222 22% 12%)"
      },
      "borders": {
        "border": "hsl(214 18% 88%)",
        "ring": "hsl(186 55% 34%)"
      },
      "states": {
        "success": "hsl(158 45% 34%)",
        "warning": "hsl(38 85% 55%)",
        "danger": "hsl(0 72% 52%)",
        "info": "hsl(205 70% 42%)"
      },
      "chart_palette": {
        "chart_1": "hsl(186 55% 34%)",
        "chart_2": "hsl(205 70% 42%)",
        "chart_3": "hsl(158 45% 34%)",
        "chart_4": "hsl(32 55% 62%)",
        "chart_5": "hsl(222 10% 55%)",
        "chart_6": "hsl(12 70% 52%)"
      },
      "semantic_mapping_to_shadcn": {
        "--background": "210 20% 98%",
        "--foreground": "222 22% 12%",
        "--card": "0 0% 100%",
        "--card-foreground": "222 22% 12%",
        "--popover": "0 0% 100%",
        "--popover-foreground": "222 22% 12%",
        "--primary": "186 55% 34%",
        "--primary-foreground": "0 0% 100%",
        "--secondary": "210 16% 96%",
        "--secondary-foreground": "222 22% 12%",
        "--muted": "210 16% 96%",
        "--muted-foreground": "215 14% 42%",
        "--accent": "32 55% 62%",
        "--accent-foreground": "222 22% 12%",
        "--destructive": "0 72% 52%",
        "--destructive-foreground": "0 0% 100%",
        "--border": "214 18% 88%",
        "--input": "214 18% 88%",
        "--ring": "186 55% 34%",
        "--radius": "0.75rem"
      }
    },
    "gradients_and_texture": {
      "rule": "Gradients only as decorative section backgrounds (<=20% viewport). Never on reading-heavy cards/tables.",
      "allowed_gradients": {
        "hero_wash": "radial-gradient(1200px 600px at 20% 0%, rgba(14,116,144,0.14) 0%, rgba(250,250,250,0) 55%), radial-gradient(900px 500px at 90% 10%, rgba(225,179,130,0.18) 0%, rgba(250,250,250,0) 60%)",
        "subtle_top_border": "linear-gradient(90deg, rgba(14,116,144,0.0), rgba(14,116,144,0.35), rgba(225,179,130,0.25), rgba(14,116,144,0.0))"
      },
      "noise_overlay": {
        "use": "Add a subtle noise overlay to the app background only (not inside cards) to avoid flatness.",
        "css_snippet": ".app-noise::before {\n  content: \"\";\n  position: fixed;\n  inset: 0;\n  pointer-events: none;\n  background-image: url('data:image/svg+xml;utf8,<svg xmlns=\"http://www.w3.org/2000/svg\" width=\"160\" height=\"160\"><filter id=\"n\"><feTurbulence type=\"fractalNoise\" baseFrequency=\"0.9\" numOctaves=\"3\" stitchTiles=\"stitch\"/></filter><rect width=\"160\" height=\"160\" filter=\"url(%23n)\" opacity=\"0.06\"/></svg>');\n  mix-blend-mode: multiply;\n  opacity: 0.35;\n}\n"
      }
    },
    "typography": {
      "font_pairing": {
        "display": "Space Grotesk",
        "body": "Inter",
        "mono": "IBM Plex Mono"
      },
      "google_fonts_import": "@import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600&family=IBM+Plex+Mono:wght@400;500&family=Space+Grotesk:wght@500;600;700&display=swap');",
      "usage": {
        "h1": "Space Grotesk 700",
        "h2": "Space Grotesk 600",
        "kpi_number": "Space Grotesk 700 (tabular numbers if available)",
        "body": "Inter 400/500",
        "code_sql": "IBM Plex Mono 400/500"
      },
      "tailwind_scale": {
        "h1": "text-4xl sm:text-5xl lg:text-6xl tracking-tight",
        "h2": "text-base md:text-lg text-muted-foreground",
        "section_title": "text-lg sm:text-xl font-semibold",
        "body": "text-sm sm:text-base",
        "small": "text-xs sm:text-sm"
      }
    },
    "spacing_and_layout": {
      "page_container": "max-w-[1200px] px-4 sm:px-6 lg:px-8",
      "grid": {
        "kpi_row": "grid grid-cols-1 sm:grid-cols-2 lg:grid-cols-4 gap-4",
        "dashboard_main": "grid grid-cols-1 lg:grid-cols-12 gap-4",
        "left_col": "lg:col-span-8",
        "right_col": "lg:col-span-4"
      },
      "card_density": "Use 2–3x more whitespace than default: card padding p-5 sm:p-6; chart blocks min-h-[280px].",
      "sticky_header": "Header sticky top-0 with backdrop blur; keep height compact (56–64px)."
    },
    "radius_shadow": {
      "radius": {
        "card": "rounded-xl",
        "button": "rounded-lg",
        "chip": "rounded-full"
      },
      "shadow": {
        "card": "shadow-[0_1px_0_rgba(15,23,42,0.04),0_12px_30px_rgba(15,23,42,0.06)]",
        "hover": "hover:shadow-[0_1px_0_rgba(15,23,42,0.06),0_18px_40px_rgba(15,23,42,0.10)]"
      }
    }
  },
  "information_architecture": {
    "nav_items": [
      { "key": "overview", "en": "Overview", "de": "Überblick" },
      { "key": "berlin", "en": "Berlin Analysis", "de": "Berlin-Analyse" },
      { "key": "compare", "en": "City Comparison", "de": "Städtevergleich" },
      { "key": "explorer", "en": "Data Explorer", "de": "Daten-Explorer" },
      { "key": "downloads", "en": "Downloads", "de": "Downloads" },
      { "key": "methodology", "en": "Methodology", "de": "Methodik" }
    ],
    "global_header": {
      "left": "Project title + small subtitle (dataset + year)",
      "center": "Nav (desktop) / hidden on mobile",
      "right": "Language toggle + GitHub/LinkedIn icon buttons + Download CTA"
    },
    "footer": {
      "content": [
        "Created by Soso Parajanashvili",
        "Dataset attribution (ImmobilienScout24 2019)",
        "Tech stack chips: PostgreSQL, FastAPI, React, Recharts, Power BI"
      ]
    }
  },
  "page_blueprints": {
    "overview": {
      "hero": {
        "layout": "Two-column: left narrative + right KPI stack",
        "left_content": [
          "H1: Germany Rental Market Analytics (Berlin Focus)",
          "H2: 268,495 listings • 2019 snapshot • SQL + Python ETL + Recharts + Power BI",
          "CTA row: View Methodology (secondary) + Download Power BI CSV (primary)"
        ],
        "right_content": [
          "Mini KPI tiles: Avg rent €/m², Median rent, Listings count, Trend YoY"
        ],
        "background": "Use hero_wash gradient + noise overlay (<=20% viewport height)."
      },
      "main": [
        "KPI grid (4 cards)",
        "Trend line chart (rent over time / by city)",
        "Top cities bar chart (top 10)",
        "Insight callouts (2–3) with bulletproof claims + methodology link"
      ]
    },
    "berlin_analysis": {
      "sections": [
        "District selector (tabs or select) + KPI strip",
        "Distribution chart: price per sqm histogram/box plot style (approx via Recharts Bar + reference lines)",
        "Property type breakdown (stacked bar)",
        "Table: top districts by median €/m² with delta badges"
      ]
    },
    "city_comparison": {
      "sections": [
        "Comparison controls: multi-select cities + metric toggle (€/m², total rent, listings)",
        "Ranked bar chart + small multiples (sparklines)",
        "Explainability panel: what drives differences (area, property type mix)"
      ]
    },
    "data_explorer": {
      "sections": [
        "Filter rail (left on desktop, drawer on mobile): city, district, price range slider, property type, rooms",
        "Search input + column visibility dropdown",
        "Data table with sticky header + pagination",
        "Empty state with guidance + reset filters"
      ]
    },
    "downloads": {
      "sections": [
        "Download cards: Power BI CSV, SQL export, Data dictionary PDF/MD, API docs",
        "Embed area: Power BI report iframe placeholder with fallback screenshot",
        "Checksum + last updated timestamp"
      ]
    },
    "methodology": {
      "sections": [
        "ETL timeline (stepper): ingest → clean → normalize → load → validate",
        "Code snippets (SQL + Python) in mono blocks",
        "Data quality metrics cards (missingness, outliers handled)",
        "Architecture diagram (simple SVG)"
      ]
    }
  },
  "components": {
    "component_path": {
      "layout": {
        "header": "/app/frontend/src/components/ui/navigation-menu.jsx + /sheet.jsx for mobile",
        "breadcrumbs": "/app/frontend/src/components/ui/breadcrumb.jsx",
        "tabs": "/app/frontend/src/components/ui/tabs.jsx",
        "separator": "/app/frontend/src/components/ui/separator.jsx"
      },
      "surfaces": {
        "card": "/app/frontend/src/components/ui/card.jsx",
        "badge": "/app/frontend/src/components/ui/badge.jsx",
        "avatar": "/app/frontend/src/components/ui/avatar.jsx"
      },
      "inputs": {
        "select": "/app/frontend/src/components/ui/select.jsx",
        "slider": "/app/frontend/src/components/ui/slider.jsx",
        "input": "/app/frontend/src/components/ui/input.jsx",
        "checkbox": "/app/frontend/src/components/ui/checkbox.jsx",
        "switch": "/app/frontend/src/components/ui/switch.jsx",
        "calendar": "/app/frontend/src/components/ui/calendar.jsx",
        "command_palette": "/app/frontend/src/components/ui/command.jsx"
      },
      "data_display": {
        "table": "/app/frontend/src/components/ui/table.jsx",
        "tooltip": "/app/frontend/src/components/ui/tooltip.jsx",
        "hover_card": "/app/frontend/src/components/ui/hover-card.jsx",
        "progress": "/app/frontend/src/components/ui/progress.jsx",
        "skeleton": "/app/frontend/src/components/ui/skeleton.jsx"
      },
      "feedback": {
        "sonner_toasts": "/app/frontend/src/components/ui/sonner.jsx",
        "alert": "/app/frontend/src/components/ui/alert.jsx",
        "dialog": "/app/frontend/src/components/ui/dialog.jsx"
      },
      "buttons": {
        "button": "/app/frontend/src/components/ui/button.jsx",
        "dropdown_menu": "/app/frontend/src/components/ui/dropdown-menu.jsx"
      }
    },
    "custom_components_to_build": [
      {
        "name": "KpiCard",
        "purpose": "Metric + delta + sparkline",
        "notes": "Use Card + Badge; delta badge uses success/danger colors; include data-testid on metric and delta."
      },
      {
        "name": "ChartCard",
        "purpose": "Consistent chart container with header, legend, and export button",
        "notes": "Use Card; header row includes title + tooltip + actions (download PNG/CSV)."
      },
      {
        "name": "FilterRail",
        "purpose": "Desktop left rail + mobile drawer",
        "notes": "Use Sheet for mobile; keep filters grouped with Separator and section labels."
      },
      {
        "name": "LanguageToggle",
        "purpose": "EN/DE toggle",
        "notes": "Use Switch or ToggleGroup; show current language label; persist in localStorage."
      }
    ]
  },
  "motion_and_microinteractions": {
    "library": {
      "recommended": "framer-motion",
      "install": "npm i framer-motion",
      "usage": "Use for page transitions, KPI entrance, hover lift. Respect prefers-reduced-motion."
    },
    "principles": [
      "Entrance: stagger KPI cards (y: 8px → 0, opacity 0 → 1, 180–240ms)",
      "Hover: cards lift 2px + shadow increase (no transform transitions globally)",
      "Charts: animate on first mount only; keep subtle",
      "Scrolling: sticky section headers for tables; avoid parallax on data-heavy pages"
    ],
    "tailwind_examples": {
      "card_hover": "transition-shadow duration-200 ease-out hover:shadow-[0_1px_0_rgba(15,23,42,0.06),0_18px_40px_rgba(15,23,42,0.10)]",
      "button_press": "active:scale-[0.98]"
    }
  },
  "data_viz_guidelines": {
    "recharts": {
      "defaults": {
        "grid": "stroke hsl(var(--border)) with opacity 0.6",
        "axis": "tick fill hsl(var(--muted-foreground)) font-size 12",
        "tooltip": "Use shadcn Card-like tooltip with border + shadow",
        "legend": "Top-right, compact, wrap"
      },
      "encoding_rules": [
        "Never rely on color alone: add labels, tooltips, or patterns",
        "Use consistent units: €/m², € total, listings count",
        "Use reference lines for median and quartiles where possible",
        "Use diverging colors only for deltas (green/red)"
      ]
    },
    "empty_states": {
      "pattern": "Skeleton while loading; then empty state with reset filters button.",
      "copy": {
        "en": "No results for the selected filters. Try widening the price range or resetting filters.",
        "de": "Keine Ergebnisse für die ausgewählten Filter. Bitte Preisspanne erweitern oder Filter zurücksetzen."
      }
    }
  },
  "power_bi_integration": {
    "embed": {
      "approach": "Use an iframe embed area inside a Card with a fallback image + link.",
      "fallback": "If iframe blocked, show screenshot + 'Open in Power BI' external link.",
      "security_note": "Do not expose secrets in frontend; embed URL should be public or proxied."
    }
  },
  "accessibility": {
    "requirements": [
      "WCAG AA contrast for text",
      "Keyboard navigable filters and tables",
      "Visible focus ring using --ring",
      "Respect prefers-reduced-motion",
      "Charts: provide aria-labels and textual summaries"
    ],
    "focus_styles": "focus-visible:outline-none focus-visible:ring-2 focus-visible:ring-ring focus-visible:ring-offset-2 focus-visible:ring-offset-background"
  },
  "testing_attributes": {
    "rule": "All interactive and key informational elements MUST include data-testid.",
    "examples": [
      "data-testid=\"language-toggle\"",
      "data-testid=\"nav-overview\"",
      "data-testid=\"kpi-avg-rent-value\"",
      "data-testid=\"data-explorer-search-input\"",
      "data-testid=\"filters-reset-button\"",
      "data-testid=\"download-powerbi-csv-button\""
    ]
  },
  "implementation_notes_for_js": {
    "react_files": "Project uses .js (not .tsx). Keep components in JS, use PropTypes if desired.",
    "i18n": {
      "recommended": "react-i18next",
      "install": "npm i i18next react-i18next",
      "scaffold": "Create /src/i18n.js with resources for en/de; wrap app with I18nextProvider; persist language in localStorage."
    },
    "icons": {
      "recommended": "lucide-react",
      "usage": "Use icons for nav + KPI context; avoid emoji icons."
    }
  },
  "image_urls": {
    "hero_background_optional": [
      {
        "url": "https://images.unsplash.com/photo-1592161461911-fe78a33235a4?crop=entropy&cs=srgb&fm=jpg&ixid=M3w4NjA1ODR8MHwxfHNlYXJjaHwyfHxCZXJsaW4lMjBza3lsaW5lJTIwZGF5dGltZXxlbnwwfHx8Ymx1ZXwxNzc2MTcyNDQ0fDA&ixlib=rb-4.1.0&q=85",
        "category": "hero",
        "description": "Berlin skyline wide shot; use as subtle masked image on hero right column (opacity 0.08–0.12)."
      }
    ],
    "downloads_powerbi_fallback": [
      {
        "url": "https://images.unsplash.com/photo-1654612675857-5ae9d311e156?crop=entropy&cs=srgb&fm=jpg&ixid=M3w4NjA1ODR8MHwxfHNlYXJjaHwxfHxCZXJsaW4lMjBza3lsaW5lJTIwZGF5dGltZXxlbnwwfHx8Ymx1ZXwxNzc2MTcyNDQ0fDA&ixlib=rb-4.1.0&q=85",
        "category": "downloads",
        "description": "City construction scene; use as fallback image behind Power BI embed placeholder (blur + low opacity)."
      }
    ],
    "methodology_header_image_optional": [
      {
        "url": "https://images.unsplash.com/photo-1567886389620-d82f8cafdc6e?crop=entropy&cs=srgb&fm=jpg&ixid=M3w4NjA4Mzl8MHwxfHNlYXJjaHwxfHxtb2Rlcm4lMjBhcGFydG1lbnQlMjBidWlsZGluZyUyMGZhY2FkZSUyMGdlcm1hbnl8ZW58MHx8fHdoaXRlfDE3NzYxNzI0NDl8MA&ixlib=rb-4.1.0&q=85",
        "category": "methodology",
        "description": "Modern apartment facade; use as thin banner (max 140px height) with overlay gradient line."
      }
    ]
  },
  "instructions_to_main_agent": [
    "Replace default CRA App.css usage; remove .App-header centering patterns. Use Tailwind layout + shadcn tokens in index.css.",
    "Update :root CSS variables in /app/frontend/src/index.css to match the token mapping above.",
    "Add Google Fonts import at top of index.css and set body font-family to Inter; headings use Space Grotesk via Tailwind className (font-[family]).",
    "Implement a sticky header with NavigationMenu (desktop) and Sheet (mobile). Include LanguageToggle and Download CTA.",
    "Ensure every nav item, filter control, download button, and KPI value has a stable data-testid.",
    "Use Recharts with the chart palette variables; keep chart backgrounds solid (no gradients).",
    "Add a small footer credit line: 'Created by Soso Parajanashvili' on every page.",
    "Bilingual: implement react-i18next; all labels, empty states, and CTA text must be translated.",
    "Power BI: embed in Downloads page inside a Card; provide fallback screenshot and external link."
  ],
  "general_ui_ux_design_guidelines_appendix": "<General UI UX Design Guidelines>\n    - You must **not** apply universal transition. Eg: `transition: all`. This results in breaking transforms. Always add transitions for specific interactive elements like button, input excluding transforms\n    - You must **not** center align the app container, ie do not add `.App { text-align: center; }` in the css file. This disrupts the human natural reading flow of text\n   - NEVER: use AI assistant Emoji characters like`🤖🧠💭💡🔮🎯📚🎭🎬🎪🎉🎊🎁🎀🎂🍰🎈🎨🎰💰💵💳🏦💎🪙💸🤑📊📈📉💹🔢🏆🥇 etc for icons. Always use **FontAwesome cdn** or **lucid-react** library already installed in the package.json\n\n **GRADIENT RESTRICTION RULE**\nNEVER use dark/saturated gradient combos (e.g., purple/pink) on any UI element.  Prohibited gradients: blue-500 to purple 600, purple 500 to pink-500, green-500 to blue-500, red to pink etc\nNEVER use dark gradients for logo, testimonial, footer etc\nNEVER let gradients cover more than 20% of the viewport.\nNEVER apply gradients to text-heavy content or reading areas.\nNEVER use gradients on small UI elements (<100px width).\nNEVER stack multiple gradient layers in the same viewport.\n\n**ENFORCEMENT RULE:**\n    • Id gradient area exceeds 20% of viewport OR affects readability, **THEN** use solid colors\n\n**How and where to use:**\n   • Section backgrounds (not content backgrounds)\n   • Hero section header content. Eg: dark to light to dark color\n   • Decorative overlays and accent elements only\n   • Hero section with 2-3 mild color\n   • Gradients creation can be done for any angle say horizontal, vertical or diagonal\n\n- For AI chat, voice application, **do not use purple color. Use color like light green, ocean blue, peach orange etc**\n\n</Font Guidelines>\n\n- Every interaction needs micro-animations - hover states, transitions, parallax effects, and entrance animations. Static = dead. \n   \n- Use 2-3x more spacing than feels comfortable. Cramped designs look cheap.\n\n- Subtle grain textures, noise overlays, custom cursors, selection states, and loading animations: separates good from extraordinary.\n   \n- Before generating UI, infer the visual style from the problem statement (palette, contrast, mood, motion) and immediately instantiate it by setting global design tokens (primary, secondary/accent, background, foreground, ring, state colors), rather than relying on any library defaults. Don't make the background dark as a default step, always understand problem first and define colors accordingly\n    Eg: - if it implies playful/energetic, choose a colorful scheme\n           - if it implies monochrome/minimal, choose a black–white/neutral scheme\n\n**Component Reuse:**\n\t- Prioritize using pre-existing components from src/components/ui when applicable\n\t- Create new components that match the style and conventions of existing components when needed\n\t- Examine existing components to understand the project's component patterns before creating new ones\n\n**IMPORTANT**: Do not use HTML based component like dropdown, calendar, toast etc. You **MUST** always use `/app/frontend/src/components/ui/ ` only as a primary components as these are modern and stylish component\n\n**Best Practices:**\n\t- Use Shadcn/UI as the primary component library for consistency and accessibility\n\t- Import path: ./components/[component-name]\n\n**Export Conventions:**\n\t- Components MUST use named exports (export const ComponentName = ...)\n\t- Pages MUST use default exports (export default function PageName() {...})\n\n**Toasts:**\n  - Use `sonner` for toasts\"\n  - Sonner component are located in `/app/src/components/ui/sonner.tsx`\n\nUse 2–4 color gradients, subtle textures/noise overlays, or CSS-based noise to avoid flat visuals.\n</General UI UX Design Guidelines>"
}
