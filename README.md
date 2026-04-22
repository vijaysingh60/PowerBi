# Global Ripple Effects - Power BI Project Pack

This repository contains a complete Power BI-ready project package for:

**Global Ripple Effects: How the Russia-Ukraine War Impacts the World Economy**

## What is included

- Sample datasets in `data/` (CSV)
- Data generation script in `scripts/generate_sample_data.py`
- Professional dark theme in `powerbi/Global_Ripple_Effects_Theme.json`
- Data model relationship spec in `powerbi/Data_Model_and_Relationships.md`
- DAX measures in `powerbi/DAX_Measures.md`
- 7-page dashboard build guide in `powerbi/Report_Build_Guide.md`
- PBIP scaffold in `pbip/`

## Dataset files

- `Oil_Prices.csv`
- `Commodity_Prices.csv`
- `Inflation.csv`
- `Stock_Market.csv`
- `Trade_Dependency.csv`
- `Country_Metadata.csv`
- `Winners_Losers.csv`
- `Event_Timeline.csv`
- `Date_Dimension.csv`
- `Cause_Effect.csv`

## Build the .pbix in Power BI Desktop

1. Open Power BI Desktop.
2. Import all CSV files from `data/`.
3. Apply relationships exactly as described in `powerbi/Data_Model_and_Relationships.md`.
4. Mark `Date_Dimension` as the date table.
5. Add DAX measures and column from `powerbi/DAX_Measures.md`.
6. Import theme file `powerbi/Global_Ripple_Effects_Theme.json`.
7. Build pages using `powerbi/Report_Build_Guide.md`.
8. Save as `Global_Ripple_Effects.pbix`.

## Use the PBIP scaffold

If you prefer Power BI Project format (`.pbip`), start from:

- `pbip/Global_Ripple_Effects.pbip`
- `pbip/README_PBIP_SCAFFOLD.md`

## Regenerate sample data

```bash
python3 scripts/generate_sample_data.py
```

This recreates all CSV files with deterministic sample values.
