# PBIP Scaffold - How to Use

This folder contains a PBIP project scaffold for your dashboard:

- `Global_Ripple_Effects.pbip`
- `Global_Ripple_Effects.Report/definition.pbir`
- `Global_Ripple_Effects.SemanticModel/definition.pbism`
- `Global_Ripple_Effects.SemanticModel/model.bim`
- `Visuals_Blueprint.csv`

## Important

PBIP metadata format can vary by Desktop version and preview settings.  
If Desktop opens this file directly, continue with the steps below.  
If it does not open, use the fallback method to bootstrap a valid PBIP with your local version.

## Method A: Open scaffold directly

1. Enable in Power BI Desktop:
   - `Options -> Preview features -> Power BI Project (.pbip) save`
2. Open `pbip/Global_Ripple_Effects.pbip`.
3. Load CSV files from `../data`.
4. Create relationships from `../powerbi/Data_Model_and_Relationships.md`.
5. Add DAX from `../powerbi/DAX_Measures.md`.
6. Import theme `../powerbi/Global_Ripple_Effects_Theme.json`.
7. Build visuals from `Visuals_Blueprint.csv`.
8. Save.

## Method B (recommended fallback): Bootstrap with your Desktop version

1. Open Power BI Desktop and create a blank report.
2. Save As -> `Power BI Project (*.pbip)` inside this `pbip/` folder.
3. Close Desktop.
4. Copy these files into the newly created PBIP project folder:
   - `../data/*`
   - `../powerbi/DAX_Measures.md`
   - `../powerbi/Data_Model_and_Relationships.md`
   - `../powerbi/Report_Build_Guide.md`
   - `../powerbi/Global_Ripple_Effects_Theme.json`
   - `Visuals_Blueprint.csv`
5. Re-open your newly saved PBIP and complete report build.

This ensures 100% compatibility with your installed Desktop build.
