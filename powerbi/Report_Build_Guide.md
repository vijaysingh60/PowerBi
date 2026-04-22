# Report Build Guide (7 Pages)

## Page 1 - Overview

- KPI cards:
  - `Oil Price Change %`
  - `Avg Inflation Increase`
  - `Stock Market % Drop`
- Timeline chart:
  - Axis: `Event_Timeline[Date]`
  - Legend/Detail: `Event_Timeline[Category]`
  - Tooltip: `Event_Timeline[Event]`
- Add a vertical reference line or annotation on `2022-02-01` with text: `War Begins - Feb 2022`.

## Page 2 - Energy Impact

- Line chart:
  - Axis: `Date_Dimension[Date]`
  - Values: `Oil_Prices[Brent_Oil_Price]`, `Oil_Prices[WTI_Oil_Price]`
  - Add analytics constant line at war start date.
- Filled map:
  - Location: `Country_Metadata[Country]`
  - Color saturation: `Trade_Dependency[Russian_Energy_Import_Percentage]`
  - Tooltip: Country, Region, Dependency %
- Insight text box (copy):
  - "The war disrupted global energy supply chains and tightened oil and gas availability, creating a supply shock that pushed global benchmark prices higher."

## Page 3 - Food and Commodity Impact

- Line chart (wheat):
  - Axis: `Date_Dimension[Date]`
  - Value: `Commodity_Prices[Wheat_Price]`
- Bar chart (food inflation impact by country):
  - Axis: `Inflation[Country]`
  - Value: `Inflation Change`
  - Visual level filter: top N countries by `Inflation Change`

## Page 4 - Inflation Analysis

- Clustered bar chart:
  - Axis: `Inflation[Country]`
  - Values: `Pre-War Avg Inflation`, `Post-War Avg Inflation`
- Slicer:
  - `Country_Metadata[Country]`
- Optional slicer:
  - `Country_Metadata[Region]`

## Page 5 - Stock Market Reaction

- Multi-line chart:
  - Axis: `Date_Dimension[Date]`
  - Legend: `Stock_Market[Index_Name]`
  - Values: `Stock_Market[Index_Value]`
- Add annotation at war start and label post-war volatility period.

## Page 6 - Winners vs Losers

- Ensure calculated column in `Winners_Losers`: `Impact_Type`
- Clustered bar chart:
  - Axis: `Winners_Losers[Country]`
  - Value: `Winners_Losers[Impact_Score]`
  - Legend: `Winners_Losers[Impact_Type]`
- Optional donut chart:
  - Legend: `Winners_Losers[Segment]`
  - Values: count of countries

## Page 7 - Global Map

- Bubble or filled map:
  - Location: `Country_Metadata[Country]`
  - Color/value: `Inflation Increase (Map)`
  - Tooltip: `Energy Dependency %`, `Inflation Increase (Map)`, Region, Income level
- Add page slicers for `Region` and `Income_Level`.

## Cause-Effect visual

Add a decomposition tree on Overview or a dedicated panel:

- Analyze: `Inflation Change` (or `Stock Change %`)
- Explain by: `Trade_Dependency[Russian_Energy_Import_Percentage]`, `Country_Metadata[Region]`, `Country_Metadata[Income_Level]`, `Winners_Losers[Impact_Type]`

Alternative flow narrative card:

`War -> Supply Disruption -> Price Increase -> Inflation -> Market Impact`

Use `Cause_Effect` table for static narrative support.
